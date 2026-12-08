"""Prepare a LaTeX paper for the check: one self-contained file the models can read.

* \\input / \\include are resolved (recursively),
* all comments are removed (they may contain notes not meant for referees, and they cost context),
* the bibliography (.bbl) is inlined in place of \\bibliography (\\bibliographystyle is kept: natbib takes
  its citation punctuation from it),
* numbered equations, captions and sections are annotated with their printed number as comments
  (``% Eq. (12)``, ``% Table 3``, ``% Figure 2``, ``% Section 2.1``), so that findings can name them.
  The numbers come from compiling a copy with auxiliary labels and reading the .aux, so unlabeled
  equations and appendices come out right. This needs a working LaTeX installation; without it
  (``numbers=False``) the file is prepared without annotations.
* optional verification: the prepared file must give the same pdftotext word stream as the original.

Files are read and written as latin-1, which round-trips any byte sequence (UTF-8 sources stay UTF-8).
"""
from __future__ import annotations

import difflib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

SINGLE_ENVS = {"equation", "multline"}
MULTI_ENVS = {"eqnarray", "align", "gather", "flalign", "alignat"}
SECTION_CMDS = ("section", "subsection", "subsubsection")


# ---------------------------------------------------------------- comments
def strip_comments(text):
    out = []
    for line in text.split("\n"):
        i, cut = 0, None
        while i < len(line):
            c = line[i]
            if c == "\\":
                i += 2
                continue
            if c == "%":
                cut = i
                break
            i += 1
        if cut is None:
            out.append(line)
            continue
        rest = line[:cut].rstrip()
        if rest.strip():
            # keep an empty comment: preserves TeX's end-of-line semantics
            out.append(rest + "%")
        # comment-only line: drop entirely (equivalent in TeX)
    return "\n".join(out)


# ---------------------------------------------------------------- parsing helpers
def match_brace(text, i):
    """text[i] == '{'; return index just after the matching '}'."""
    assert text[i] == "{", text[i:i + 30]
    depth = 0
    while i < len(text):
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError("unbalanced braces")


def skip_ws(text, i):
    while i < len(text) and text[i] in " \t\n":
        i += 1
    return i


def after_command_args(text, i):
    """i points after a command name; skip optional [..] and one {..}."""
    j = skip_ws(text, i)
    if j < len(text) and text[j] == "[":
        depth = 0
        while True:
            if text[j] == "[":
                depth += 1
            elif text[j] == "]":
                depth -= 1
                if depth == 0:
                    j += 1
                    break
            j += 1
        j = skip_ws(text, j)
    return match_brace(text, j)


def split_rows(body):
    """Split an eqnarray/align body at top-level \\\\.

    Returns list of (seg_start, seg_end, after_break) relative to body,
    where after_break is the index after the \\\\ (and optional [..]) or None
    for the last segment.
    """
    rows, start, i, brace, env = [], 0, 0, 0, 0
    while i < len(body):
        if body.startswith("\\begin{", i):
            env += 1
            i += 7
            continue
        if body.startswith("\\end{", i):
            env -= 1
            i += 5
            continue
        c = body[i]
        if c == "\\":
            if body.startswith("\\\\", i) and brace == 0 and env == 0:
                j = i + 2
                if j < len(body) and body[j] == "*":
                    j += 1
                k = skip_ws(body, j)
                if k < len(body) and body[k] == "[":
                    j = body.index("]", k) + 1
                rows.append((start, i, j))
                start = i = j
                continue
            i += 2
            continue
        if c == "{":
            brace += 1
        elif c == "}":
            brace -= 1
        i += 1
    rows.append((start, len(body), None))
    return rows


NONUMBER = ["nonumber", "notag"]


def nonumber_aliases(text):
    """Macros the paper defines as \\nonumber or \\notag (e.g. \\def\\nn{\\nonumber})."""
    pat = (r"\\(?:(?:re|provide|new)command\*?\s*\{?\s*\\([A-Za-z]+)\s*\}?|def\s*\\([A-Za-z]+))"
           r"\s*(?:\[0\])?\s*\{\s*\\(?:nonumber|notag)\s*\}")
    return sorted({a or b for a, b in re.findall(pat, text)})


def has_nonumber(s, names=None):
    names = names or NONUMBER
    return re.search(r"\\(%s)(?![A-Za-z])" % "|".join(map(re.escape, names)), s) is not None


def last_content(text, start, end):
    """index after last non-whitespace char in text[start:end] (or None)."""
    j = end
    while j > start and text[j - 1] in " \t\n":
        j -= 1
    return j if j > start else None


# ---------------------------------------------------------------- annotation
def find_targets(text):
    """Return list of (kind, label_pos, annot_pos)."""
    targets = []
    nonum = NONUMBER + nonumber_aliases(text)
    # equations
    for m in re.finditer(r"\\begin\{(\w+)\}", text):
        env = m.group(1)
        if env not in SINGLE_ENVS and env not in MULTI_ENVS:
            continue
        b0 = m.end()
        if env == "alignat":  # skip {n} argument
            b0 = match_brace(text, skip_ws(text, b0))
        b1 = text.index("\\end{%s}" % env, b0)
        body = text[b0:b1]
        if env in SINGLE_ENVS:
            if has_nonumber(body, nonum):
                continue
            p = last_content(text, b0, b1)
            targets.append(("eq", p, p))
            continue
        for s, e, after in split_rows(body):
            seg = body[s:e]
            if not seg.strip() or has_nonumber(seg, nonum):
                continue
            p = last_content(text, b0 + s, b0 + e)
            annot = b0 + after if after is not None else p
            targets.append(("eq", p, annot))
    # captions
    for m in re.finditer(r"\\caption(?![a-zA-Z])", text):
        end = after_command_args(text, m.end())
        envs = [(mm.start(), mm.group(1)) for mm in
                re.finditer(r"\\begin\{(figure|table)\*?\}", text[:m.start()])]
        kind = envs[-1][1] if envs else "figure"
        targets.append((kind, end, end))
    # sections
    for m in re.finditer(r"\\(%s)(?![a-zA-Z*])" % "|".join(SECTION_CMDS), text):
        end = after_command_args(text, m.end())
        targets.append(("sec", end, end))
    targets.sort(key=lambda t: t[1])
    return targets


LABEL_NAME = {"eq": "Eq. ({})", "figure": "Figure {}", "table": "Table {}",
              "sec": "Section {}"}


def insert_labels(text, targets):
    out, last = [], 0
    for n, (kind, lp, _) in sorted(enumerate(targets), key=lambda t: t[1][1]):
        out.append(text[last:lp])
        out.append("\\label{auto%s:%d}" % (kind, n))
        last = lp
    out.append(text[last:])
    return "".join(out)


def insert_annotations(text, targets, numbers):
    """Insert the number comments. Targets without a number in the .aux are skipped.
    Returns (annotated text, list of skipped (label, line number in the flattened text, line text))."""
    inserts, missing = [], []
    for n, (kind, lp, ap) in enumerate(targets):
        num = numbers.get("auto%s:%d" % (kind, n))
        if num is None:
            line_no = text.count("\n", 0, lp) + 1
            b = text.rfind("\n", 0, lp) + 1
            e = text.find("\n", lp)
            missing.append(("auto%s:%d" % (kind, n), line_no, text[b:e if e >= 0 else None].strip()[:100]))
            continue
        note = "% " + LABEL_NAME[kind].format(num)
        # end of line after ap only whitespace -> append there, else add newline
        eol = text.find("\n", ap)
        eol = len(text) if eol < 0 else eol
        if text[ap:eol].strip() == "":
            inserts.append((ap, eol, " " + note))
        else:
            k = skip_ws(text, ap) if text[ap:eol].startswith(" ") else ap
            inserts.append((ap, k, " " + note + "\n"))
    out, last = [], 0
    for a, b, s in sorted(inserts):
        out.append(text[last:a])
        out.append(s)
        last = b
    out.append(text[last:])
    return "".join(out), missing


def duplicate_numbers(targets, numbers):
    """Equation numbers given to more than one target: a sign of rows that LaTeX does not number although
    they carry no \\nonumber the script recognises (e.g. an unknown macro)."""
    seen = {}
    for n, (kind, *_) in enumerate(targets):
        num = numbers.get("auto%s:%d" % (kind, n))
        if kind == "eq" and num is not None:
            seen.setdefault(num, []).append(n)
    return sorted(k for k, v in seen.items() if len(v) > 1)


def latex_errors(work, stem, limit=5):
    """First error messages ('! ...' plus the line reference) of the LaTeX log."""
    log = work / (stem + ".log")
    if not log.exists():
        return []
    lines = log.read_text(encoding="latin-1").splitlines()
    out = []
    for i, l in enumerate(lines):
        # amsmath complains about two labels in one equation: caused by the auxiliary label next to the
        # author's own; the auxiliary label (inserted last) is the one that is kept, so this is harmless
        if l.startswith("! ") and "Multiple \\label's" not in l:
            ref = next((x.strip() for x in lines[i + 1:i + 6] if x.startswith("l.")), "")
            out.append(f"{l[2:].strip()} {ref}".strip())
            if len(out) >= limit:
                break
    return out


# ---------------------------------------------------------------- compile
def compile_tex(srcdir, stem, tex, engine, workdir):
    work = Path(workdir) / "build"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(srcdir, work)
    for ext in (".aux", ".log", ".pdf", ".dvi", ".out"):
        (work / (stem + ext)).unlink(missing_ok=True)
    (work / (stem + ".tex")).write_text(tex, encoding="latin-1")
    for _ in range(3):
        r = subprocess.run([engine, "-interaction=nonstopmode", stem + ".tex"],
                           cwd=work, capture_output=True, text=True,
                           errors="replace")
    if engine == "latex":
        subprocess.run(["dvipdfmx", "-q", stem + ".dvi"], cwd=work,
                       capture_output=True)
    pdf = work / (stem + ".pdf")
    if not pdf.exists():
        sys.stderr.write(r.stdout[-3000:])
        raise RuntimeError("compilation failed")
    return work


def read_aux_numbers(aux):
    nums = {}
    for m in re.finditer(r"\\newlabel\{(auto\w+:\d+)\}\{\{([^{}]*)\}",
                         aux.read_text(encoding="latin-1")):
        nums[m.group(1)] = m.group(2)
    return nums


def pdftext(pdf):
    t = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True,
                       text=True, errors="replace").stdout
    # compare word streams: insensitive to ligatures and line breaking
    return unicodedata.normalize("NFKC", t).split()



# ---------------------------------------------------------------- \input / \include
INPUT_RE = re.compile(r"\\(input|include)\s*\{([^}]+)\}|\\input\s+([^\s{}\\]+)")


def resolve_inputs(text: str, srcdir: Path, depth: int = 0) -> str:
    if depth > 20:
        raise RuntimeError("\\input nesting too deep")

    def repl(m):
        name = (m.group(2) or m.group(3)).strip()
        for cand in (srcdir / name, srcdir / f"{name}.tex"):
            if cand.is_file() and cand.suffix in (".tex", ""):
                sub = strip_comments(cand.read_text(encoding="latin-1"))
                sub = resolve_inputs(sub, srcdir, depth + 1)
                if m.group(1) == "include":  # \include = \clearpage + \input + \clearpage
                    return "\\clearpage\n" + sub + "\n\\clearpage\n"
                return sub
        return m.group(0)  # not a local .tex file (e.g. a figure or a package file): keep
    return INPUT_RE.sub(repl, text)


def guess_engine(text: str) -> str:
    """latex+dvipdfmx for PostScript figures, else pdflatex."""
    if re.search(r"\\(psfig|epsfig|epsfbox)\b", text) or re.search(r"\\includegraphics(\[[^]]*\])?\{[^}]+\.e?ps\}", text):
        return "latex"
    return "pdflatex"


def flatten(main: Path) -> str:
    """Single-file source: comments removed, inputs resolved, .bbl inlined."""
    srcdir = main.parent
    text = strip_comments(main.read_text(encoding="latin-1"))
    text = resolve_inputs(text, srcdir)
    if re.search(r"\\bibliography\{", text):
        bbl = main.with_suffix(".bbl")
        if not bbl.exists():
            sys.stderr.write(f"warning: {bbl.name} not found; the reference list will be missing. Run bibtex "
                             f"(or compile the paper once) first.\n")
        else:
            bbltext = strip_comments(bbl.read_text(encoding="latin-1")).strip()
            text = re.sub(r"\\bibliography\{[^}]*\}", lambda m: bbltext, text)
    return text


def prepare(main: Path, out: Path, engine: str = "auto", numbers: bool = True, verify: bool = False) -> dict:
    """Write the prepared single-file version of `main` to `out`. Returns a small summary."""
    main = Path(main).resolve()
    text = flatten(main)
    if engine == "auto":
        engine = guess_engine(text)
    summary = {"engine": engine, "numbers": False}
    final = text
    if numbers:
        if not shutil.which(engine):
            sys.stderr.write(f"warning: {engine} not found; preparing without number annotations\n")
        else:
            targets = find_targets(text)
            try:
                with tempfile.TemporaryDirectory() as tmp:
                    work = compile_tex(main.parent, main.stem, insert_labels(text, targets), engine, tmp)
                    nums = read_aux_numbers(work / (main.stem + ".aux"))
                    errors = latex_errors(work, main.stem)
                    final, missing = insert_annotations(text, targets, nums)
                    summary["numbers"] = True
                    if errors:
                        summary["latex_errors"] = len(errors)
                        sys.stderr.write("warning: LaTeX reported errors while determining the numbers (numbers after "
                                         "the first error may be missing or wrong); first errors in the log:\n"
                                         + "".join(f"  {e}\n" for e in errors))
                    if missing:
                        summary["not_annotated"] = len(missing)
                        sys.stderr.write(
                            f"warning: {len(missing)} of {len(targets)} numbered objects got no number and are not "
                            f"annotated. Usually they are not typeset at all (inside \\iffalse...\\fi, a comment "
                            f"environment, an unused macro definition), or LaTeX stopped before them. "
                            f"Line numbers refer to the prepared file without annotations:\n"
                            + "".join(f"  {lab}  line {ln}: {snip}\n" for lab, ln, snip in missing))
                    dups = duplicate_numbers(targets, nums)
                    if dups:
                        summary["duplicate_equation_numbers"] = dups
                        sys.stderr.write(f"warning: equation number(s) {', '.join(dups)} were assigned to several "
                                         f"rows; probably a row is unnumbered through a macro the script does not "
                                         f"know. Check these annotations.\n")
                    skipped = {lab for lab, *_ in missing}
                    counts = {}
                    for n, (k, *_) in enumerate(targets):
                        if f"auto{k}:{n}" not in skipped:
                            counts[k] = counts.get(k, 0) + 1
                    summary["annotated"] = counts
                    if verify:
                        work = compile_tex(main.parent, main.stem, final, engine, tmp)
                        got = pdftext(work / (main.stem + ".pdf"))
                        work = compile_tex(main.parent, main.stem, main.read_text(encoding="latin-1"), engine, tmp)
                        own = pdftext(work / (main.stem + ".pdf"))
                        diff = [l for l in difflib.unified_diff(own, got, lineterm="", n=0)
                                if l[:1] in "+-" and not l.startswith(("+++", "---"))]
                        summary["verify_word_differences"] = len(diff)
            except (RuntimeError, ValueError) as e:
                sys.stderr.write(f"warning: numbering failed ({e}); preparing without number annotations\n")
                final = text
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(final, encoding="latin-1")
    return summary
