"""The check pipeline: candidates -> merge -> refutation -> report.

1. Candidates: each configured model reads the whole prepared paper in one chat call and writes a review
   (prompt review.txt); optionally one recompute pass by a tool-using agent (recompute.txt).
2. Merge: one model call groups the findings of all candidate runs by underlying problem (merge.txt).
3. Refutation: per group, an agent with Python and the whole paper tries to refute the suspicion and writes
   one verdict per distinct claim: confirmed / refuted / unclear (refute.txt). With refute.runs > 1 a claim is
   reported as confirmed only if every run confirms the group.
4. Report (report.md) in the same format as the candidate reviews.

Every stage writes its results into the run directory and is skipped when they exist, so an interrupted
run resumes where it stopped.
"""
from __future__ import annotations

import json
import re
import shutil
import time
from pathlib import Path

from . import config as config_mod
from .agent import run_agent
from .ollama import Ollama

PROMPT_DIR = Path(__file__).resolve().parent / "prompts"
# replaces {network} in the agent prompts, depending on agent.allow_network
NETWORK_ON = """Internet access is available, for the literature only. Rules for the literature:
- Look up cited works where a claim depends on them: resolve DOIs (https://doi.org/<doi>, follow redirects;
  metadata from https://api.crossref.org/works/<doi>), search arXiv (http://export.arxiv.org/api/query?search_query=...).
- Send only bibliographic data (DOIs, arXiv identifiers, titles, author names, journal, year). Never send text,
  equations, numbers or results of the paper.
- Quote the command and the relevant part of the answer as evidence. A failed lookup (network error, timeout,
  ambiguous answer) proves nothing: the verdict is then unclear.
- Specific numbers or results quoted from other papers count as checked only if the retrieved record shows them."""
NETWORK_OFF = """There is no internet access; do not try to use it. Rules for the literature: judge statements about other
papers only from the paper itself and from well-established textbook knowledge of the field. The existence,
bibliographic data or specific results of cited works cannot be checked: such claims are unclear, unless the
paper itself is inconsistent about them."""
SEVERITY_ORDER = {"major": 0, "minor": 1, "typo": 2}
STAGES = ("candidates", "merge", "refute", "report")


class Run:
    def __init__(self, cfg: dict, paper: Path, run_dir: Path):
        self.cfg = cfg
        self.paper = paper
        self.dir = run_dir
        self.dir.mkdir(parents=True, exist_ok=True)
        self.ollama = Ollama(cfg["ollama"]["url"], cfg["ollama"]["keep_alive"])
        self.python = config_mod.agent_python(cfg)

    # ------------------------------------------------------------ helpers
    def log(self, msg: str):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
        print(line, flush=True)
        with open(self.dir / "pipeline.log", "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def prompt(self, name: str) -> str:
        custom = Path(self.cfg["prompts"]["dir"]).expanduser() if self.cfg["prompts"]["dir"] else None
        path = custom / f"{name}.txt" if custom and (custom / f"{name}.txt").exists() else PROMPT_DIR / f"{name}.txt"
        network = NETWORK_ON if self.cfg["agent"]["allow_network"] else NETWORK_OFF
        return path.read_text(encoding="utf-8").replace("{python}", self.python).replace("{network}", network)

    def unload(self):
        if self.cfg["ollama"]["unload_between_stages"]:
            self.ollama.unload_all()

    def agent_dir(self, path: Path) -> Path:
        if path.exists():
            shutil.rmtree(path)
        path.mkdir(parents=True)
        shutil.copy(self.paper, path / "paper.tex")
        return path

    # ------------------------------------------------------------ stage 1
    def candidates(self):
        cdir = self.dir / "candidates"
        cdir.mkdir(exist_ok=True)
        tex = self.paper.read_text(encoding="latin-1")
        user = (f"{self.prompt('review')}\n\n{self.prompt('session_note')}\n"
                f"ATTACHED FILE: {self.paper.name}\n\n```latex\n{tex}\n```\n")
        for c in self.cfg["candidates"]:
            name = c["model"].replace(":", "-").replace("/", "-")
            out = cdir / f"{name}.md"
            if out.exists():
                continue
            self.unload()
            answer, thinking, stats, wall = self.ollama.chat_budget_forced(
                c["model"], user, c["think"], c["num_predict"], c["num_ctx"], c["think_budget"])
            review, source = extract_review(answer, thinking)
            stats.update({"wall_seconds": round(wall, 1), "review_source": source, **c})
            (cdir / f"{name}.raw.json").write_text(json.dumps({"stats": stats, "thinking": thinking,
                                                               "answer": answer}, ensure_ascii=False, indent=1))
            out.write_text(review, encoding="utf-8")
            self.log(f"candidate {c['model']}: {wall / 60:.1f} min, done_reason {stats.get('done_reason')}, "
                     f"{len(split_findings(review))} findings")
        rc_cfg = self.cfg["recompute"]
        out = cdir / "recompute.md"
        if rc_cfg["enabled"] and not out.exists():
            wd = self.agent_dir(cdir / "recompute")
            self.unload()
            rc, wall = run_agent(self.cfg, rc_cfg["model"], wd, self.prompt("recompute"), cdir / "recompute.jsonl")
            review = wd / "review.md"
            out.write_text(review.read_text(encoding="utf-8") if review.exists() else "", encoding="utf-8")
            self.log(f"candidate recompute ({rc_cfg['model']}): exit {rc}, {wall / 60:.1f} min, "
                     f"{len(split_findings(out.read_text(encoding='utf-8')))} findings")

    # ------------------------------------------------------------ stage 2
    def merge(self) -> dict:
        out = self.dir / "merge.json"
        if out.exists():
            return json.loads(out.read_text(encoding="utf-8"))
        findings = {}
        runs = sorted((self.dir / "candidates").glob("*.md"))
        for r, path in enumerate(runs, 1):
            for fid, block in split_findings(path.read_text(encoding="utf-8")):
                findings[f"R{r}-{fid}"] = {"run": path.stem, "text": block}
        self.log(f"merge: {len(findings)} findings from {len(runs)} candidate runs")
        schema = {"type": "object", "properties": {"groups": {"type": "array", "items": {
            "type": "object", "properties": {"ids": {"type": "array", "items": {"type": "string"}},
                                             "title": {"type": "string"}}, "required": ["ids", "title"]}}},
                  "required": ["groups"]}
        groups = []
        if findings:
            m = self.cfg["merge"]
            listing = "\n\n".join(f"[{k}]\n{v['text']}" for k, v in findings.items())
            self.unload()
            answer, thinking, stats, wall = self.ollama.chat(m["model"], self.prompt("merge") + "\n" + listing,
                                                             m["think"], m["num_predict"], m["num_ctx"], fmt=schema)
            (self.dir / "merge.raw.json").write_text(json.dumps({"stats": stats, "thinking": thinking,
                                                                 "answer": answer}, ensure_ascii=False, indent=1))
            self.log(f"merge ({m['model']}): {wall / 60:.1f} min, done_reason {stats.get('done_reason')}")
            try:
                groups = json.loads(answer)["groups"]
            except (json.JSONDecodeError, KeyError, TypeError):
                self.log("merge: answer is not valid JSON; every finding becomes its own group")
        seen, clean = set(), []
        for g in groups:  # every id exactly once; unknown ids dropped; missing ids become singletons
            ids = [i for i in g.get("ids", []) if i in findings and i not in seen]
            seen.update(ids)
            if ids:
                clean.append({"ids": ids, "title": g.get("title", "")})
        for k in findings:
            if k not in seen:
                clean.append({"ids": [k], "title": "(not grouped)"})
        for n, g in enumerate(clean, 1):
            g["gid"] = f"G{n:02d}"
            g["runs"] = sorted({findings[i]["run"] for i in g["ids"]})
        result = {"n_runs": len(runs), "runs": [p.stem for p in runs], "findings": findings, "groups": clean}
        out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
        self.log(f"merge: {len(clean)} groups")
        return result

    # ------------------------------------------------------------ stage 3
    def refute(self, merged: dict):
        rdir = self.dir / "refute"
        rdir.mkdir(exist_ok=True)
        r_cfg = self.cfg["refute"]
        prompt = self.prompt("refute")
        unloaded = False
        groups = merged["groups"][:r_cfg["max_groups"] or None]
        for g in groups:
            for k in range(1, r_cfg["runs"] + 1):
                tag = g["gid"] if r_cfg["runs"] == 1 else f"{g['gid']}_run{k}"
                if (rdir / f"{tag}.done").exists():
                    continue
                wd = self.agent_dir(rdir / tag)
                reports = "\n\n".join(f"## Report {n}\n\n{merged['findings'][i]['text']}"
                                      for n, i in enumerate(g["ids"], 1))
                (wd / "candidate.md").write_text(f"# Suspected error\n\n{reports}\n", encoding="utf-8")
                if not unloaded:
                    self.unload()
                    unloaded = True
                rc, wall = run_agent(self.cfg, r_cfg["model"], wd, prompt, rdir / f"{tag}.jsonl")
                verdict = "+".join(v for v, _ in read_verdicts(wd / "verdict.md"))
                (rdir / f"{tag}.done").write_text(f"exit {rc}, {wall:.0f} s, {verdict}\n")
                self.log(f"refute {tag} ({len(g['ids'])} reports): {verdict}, exit {rc}, {wall / 60:.1f} min "
                         f"- {g['title']}")

    def group_verdicts(self, g: dict):
        """Verdict blocks of a group, combined over the refutation runs."""
        runs = self.cfg["refute"]["runs"]
        rdir = self.dir / "refute"
        if runs == 1:
            return read_verdicts(rdir / g["gid"] / "verdict.md")
        per_run = [read_verdicts(rdir / f"{g['gid']}_run{k}" / "verdict.md") for k in range(1, runs + 1)]
        all_confirm = all(any(v == "confirmed" for v, _ in blocks) for blocks in per_run)
        out = []
        for v, body in per_run[0]:
            if v == "confirmed" and not all_confirm:
                v, body = "unclear", body + "\n- Note: the independent refutation runs disagreed on this group."
            out.append((v, body))
        return out

    # ------------------------------------------------------------ stage 4
    def report(self, merged: dict):
        rows = {"confirmed": [], "unclear": [], "refuted": []}
        for g in merged["groups"][:self.cfg["refute"]["max_groups"] or None]:
            for verdict, body in self.group_verdicts(g):
                key = verdict if verdict in ("confirmed", "refuted") else "unclear"
                sev = field(body, "Severity").lower().strip("*` ").split()
                rows[key].append({"g": g, "body": body, "sev": SEVERITY_ORDER.get(sev[0] if sev else "", 3)})
        n_runs = merged["n_runs"]
        c = self.cfg
        out = [f"# Review of {self.paper.name}", "", "## Run information",
               "- Tool: paper-check-local (candidates -> merge -> refutation by a tool-using agent)",
               f"- Candidate runs: {', '.join(merged['runs'])}",
               f"- Merge model: {c['merge']['model']}; refutation model: {c['refute']['model']} "
               f"({c['refute']['runs']} run(s) per group)",
               f"- Groups after merging: {len(merged['groups'])}; verdicts (one per distinct claim): "
               f"confirmed {len(rows['confirmed'])}, unclear {len(rows['unclear'])}, refuted {len(rows['refuted'])}",
               "- All findings were produced by local language models. Check every finding yourself before "
               "acting on it.", "", "## Findings", ""]
        n = 0
        for key, label in (("confirmed", "confirmed by the refutation agent"), ("unclear", "not decided")):
            for r in sorted(rows[key], key=lambda r: (r["sev"], -len(r["g"]["runs"]))):
                n += 1
                out += [f"### F{n} ({label})",
                        f"- Found by: {len(r['g']['runs'])} of {n_runs} candidate runs "
                        f"({', '.join(r['g']['runs'])}); group {r['g']['gid']}"]
                if r["body"]:
                    out += [l for l in r["body"].splitlines() if not re.match(r"^-\s*\**Verdict", l)]
                else:
                    out += ["- No verdict was written; the original report follows.", "",
                            merged["findings"][r["g"]["ids"][0]]["text"]]
                out.append("")
        if not n:
            out += ["None.", ""]
        out += ["## Refuted candidates", ""]
        for r in rows["refuted"]:
            out.append(f"- {r['g']['gid']} ({len(r['g']['runs'])} of {n_runs} runs): {r['g']['title']} — "
                       f"{field(r['body'], 'Reason for verdict')}")
        (self.dir / "report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
        self.log(f"report: {len(rows['confirmed'])} confirmed, {len(rows['unclear'])} unclear, "
                 f"{len(rows['refuted'])} refuted -> {self.dir / 'report.md'}")

    # ------------------------------------------------------------ all
    def run(self, stop_after: str | None = None):
        t0 = time.time()
        self.log(f"start {self.paper}")
        models = {c["model"] for c in self.cfg["candidates"]} | {self.cfg["merge"]["model"],
                                                                 self.cfg["refute"]["model"]}
        if self.cfg["recompute"]["enabled"]:
            models.add(self.cfg["recompute"]["model"])
        self.ollama.check_models(sorted(models))
        self.candidates()
        if stop_after == "candidates":
            return
        merged = self.merge()
        if stop_after == "merge":
            return
        self.refute(merged)
        if stop_after == "refute":
            return
        self.report(merged)
        self.log(f"done after {(time.time() - t0) / 60:.1f} min")


# ---------------------------------------------------------------- parsing
FINDING_HEAD = re.compile(r"^#{2,4}\s*\**\s*F(\d+)\b.*$", re.M)
SECTION_HEAD = re.compile(r"^#{1,2}\s+\S.*$", re.M)
VERDICT = re.compile(r"Verdict\**:?\**\s*:?\s*\**\s*`?(confirmed|refuted|unclear)", re.I)


def extract_review(answer: str, thinking: str):
    """The review is the longest fenced markdown block of the answer, else the answer itself; some models write
    it into the thinking channel and leave the answer empty, then the last '# Review' block of the thinking."""
    blocks = re.findall(r"```(?:markdown|md)?\s*\n(.*?)\n```", answer, re.S)
    if blocks:
        return max(blocks, key=len), "answer"
    if answer.strip():
        return answer, "answer"
    i = thinking.rfind("# Review of")
    if i >= 0:
        return re.sub(r"\n```\s*$", "", thinking[i:].rstrip()), "thinking"
    return "", "none"


def split_findings(review: str):
    """Finding blocks '### F<n> ...' of a review, up to the next finding or the next level-1/2 heading."""
    heads = list(FINDING_HEAD.finditer(review))
    blocks = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(review)
        sec = SECTION_HEAD.search(review, h.end(), end)
        if sec:
            end = sec.start()
        blocks.append((f"F{h.group(1)}", review[h.start():end].strip()))
    return blocks


def read_verdicts(path: Path):
    """[(verdict, block text)], one per '# Verdict' block of verdict.md."""
    if not path.exists():
        return [("no verdict", "")]
    text = path.read_text(encoding="utf-8")
    blocks = [b.strip() for b in re.split(r"^#\s*Verdict\b.*$", text, flags=re.M)[1:] if b.strip()] or [text]
    out = []
    for b in blocks:
        m = VERDICT.search(b)
        out.append((m.group(1).lower() if m else "no verdict", b))
    return out


def field(text: str, name: str) -> str:
    m = re.search(rf"^-\s*\**{name}\**:\**\s*(.*)$", text, re.M | re.I)
    return m.group(1).strip() if m else ""
