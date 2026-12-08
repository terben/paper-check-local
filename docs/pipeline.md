# How the pipeline works

```
paper.tex (prepared)
   │
   ├── 1. Candidates ── each candidate model: review prompt + whole paper, one chat call  ──► candidates/<model>.md
   │                 └─ recompute agent: Python, recomputes tables/equations/numbers       ──► candidates/recompute.md
   ▼
   2. Merge ────────── one model groups all findings by underlying problem (JSON)          ──► merge.json
   ▼
   3. Refutation ───── per group: an agent with Python and the whole paper tries to refute ──► refute/Gnn/verdict.md
   │                   it; one verdict per distinct claim: confirmed / refuted / unclear
   ▼
   4. Report ───────── confirmed, then unclear findings, then the list of refuted ones     ──► report.md
```

## Why this design

Measured on the test cases (see [testcases.md](testcases.md)):

- A **single local model** reading the whole paper finds 1–6 of 8 planted errors per paper, and different
  models find different errors. The union of several models finds much more, but also contains many false
  alarms. Hence: several candidate models, then filtering.
- Errors in long tables or between equations and tabulated values need **computation**. Models without
  tools rarely recompute row by row; an agent that writes Python scripts does (recompute pass).
- **Refutation per finding**, with fresh context, the whole paper and Python, removes most false alarms of
  the candidates. Its rules came from the measurements: judge every distinct claim separately; refute only
  with evidence (a quotation or a computation), otherwise "unclear"; recompute the questioned place
  yourself instead of checking the reviewer's arithmetic; values quoted from other papers cannot be
  checked without them ("unclear").
- Control by **Python, not by the model**: local models plan badly over long tasks, so every stage is a
  short, separate task. All intermediate results are files, and an interrupted run resumes.

## Prompts

The four prompts are listed and explained in [prompts.md](prompts.md), together with advice on adapting
them (`prompts.dir` in the configuration).

## Stages in detail

### 0. Preparation (`paper-check prepare`)

Makes one self-contained file: `\input`/`\include` resolved, comments removed, `.bbl` inlined, and the
printed numbers of equations, tables, figures and sections added as comments (`% Eq. (12)`,
`% Table 3`, `% Figure 2`, `% Section 2.1`). The numbers come from compiling a copy with auxiliary labels
(needs LaTeX; without it the annotations are skipped and findings refer to labels or text instead).
`--verify` checks that the prepared file typesets to the same words as the original. Figures are not
passed to the models.

Warnings of `prepare` and what they mean:

- *N of M numbered objects got no number and are not annotated*, with label, line and text of each: the
  script found an equation, caption or section that LaTeX did not number, usually because it is not
  typeset at all (inside `\iffalse … \fi`, a `comment` environment, an unused macro definition) or because
  LaTeX stopped before it. These objects are left without annotation; all others are annotated. Line
  numbers refer to the prepared file without annotations (`prepare --no-numbers` writes exactly that file).
- *LaTeX reported errors while determining the numbers*, with the first errors from the log: numbers
  after the first error may be missing or wrong. Typical causes are missing figure files, packages or class
  files in the paper's directory; the paper should compile there without errors.
- *equation number(s) … were assigned to several rows*: a row of an `eqnarray`/`align` is unnumbered
  through a macro the script does not know (`\nonumber`, `\notag` and macros defined as one of them, such as
  `\def\nn{\nonumber}`, are recognised). Check those annotations.

Without annotations the check still works; findings then refer to section titles, `\label` names or quoted
text instead of printed numbers.

### 1. Candidates

- **Review calls** (`prompts/review.txt`, the same prompt that was given to ChatGPT for the comparison):
  a referee-style error check with a fixed Markdown output (findings F1, F2, … with location, category,
  severity, confidence, quote, problem, evidence, correction). One `/api/chat` call per model, no tools.
  Thinking models may think long; `num_predict` caps the output, and `think_budget` enables budget
  forcing (cut the thinking and ask for the answer without thinking, with the thinking as notes) for
  models that otherwise never finish (qwen4).
- **Recompute agent** (`prompts/recompute.txt`): a Claude Code agent (model served by Ollama) in a
  directory that contains only `paper.tex`. It finds everything that can be recomputed from other
  information in the paper, writes and runs `check_*.py` scripts, and reports disagreements beyond the
  quoted precision.

### 2. Merge

All findings are listed with IDs (`R2-F5` = run 2, finding 5); one model call (`prompts/merge.txt`,
JSON schema output) groups findings about the same problem. IDs the model forgets become groups of their
own, so nothing is lost. `merge.json` keeps every finding with its source.

### 3. Refutation

For every group, a fresh agent gets `paper.tex` and `candidate.md` (all reports of the group) and
`prompts/refute.txt`. It writes `verdict.md` with one block per distinct claim (verdict, location,
category, severity, exact quote, problem as now understood, evidence, correction, reason) and keeps its
scripts (`check_*.py`, `check_*.out`) next to it. With `refute.runs = N > 1`, each group is refuted N
times independently; a claim is reported as confirmed only if all runs confirm the group, otherwise as
unclear.

### 4. Report

`report.md` uses the same format as the candidate reviews: confirmed findings first (sorted by severity
and by the number of candidate runs that reported them), then undecided ones, then one line per refuted
candidate with the agent's reason. Each finding names the group (`refute/Gnn/`) where its evidence is.

## Run directory

```
<run>/
  pipeline.log                 timings and verdicts of every step
  candidates/<model>.md        candidate reviews (+ .raw.json: thinking, answer, token counts)
  candidates/recompute/        recompute agent's directory (scripts, review.md); recompute.jsonl = transcript
  merge.json, merge.raw.json   findings, groups; raw model answer
  refute/Gnn/                  candidate.md, verdict.md, check_*.py/.out; Gnn.jsonl = agent transcript
  report.md                    the result
```

## Confidentiality and safety

- **Model calls** go only to the configured Ollama server, which must be on this machine unless
  `ollama.allow_remote = true`. Claude Code is only the agent harness: its API calls are redirected to
  Ollama (`ANTHROPIC_BASE_URL`), any Anthropic keys in the environment are removed for the agent processes,
  and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` switches off telemetry, error reports and update checks.
- **Literature lookups** (default `agent.allow_network = true`): the refutation agents may look up cited
  works on the internet: resolve DOIs at doi.org, read metadata from the Crossref API, search arXiv. The
  prompt tells them to send only bibliographic data (DOIs, arXiv identifiers, titles, author names, journal,
  year) and never text, equations, numbers or results of the paper. This is an instruction to a model, not
  a technical guarantee; agents have also used other services (a search engine, a publisher's web page) for
  the same purpose. The agent transcripts (`refute/Gnn.jsonl`) show every command.
- **No network for the agents** (`agent.allow_network = false`): each agent runs in its own network
  namespace (bubblewrap) in which the only reachable address is a bridge to the local Ollama server; all
  other connections fail. Literature claims then end as "unclear". Requires `bwrap` and `socat`. Use this
  for confidential manuscripts whose reference list or topic must not become visible to outside services.
  (Claude Code's own Bash sandbox settings did not block network access in our tests, hence the namespace.)
- The agents run with `--permission-mode bypassPermissions` and the tools Bash, Read, Write, Edit, Glob,
  Grep. They work in their own directory, but they can execute arbitrary shell commands as your user and
  read and write everything your user can. Run the tool under a user/account, container or machine where
  that is acceptable.
- Claude Code loads every `CLAUDE.md` in the working directory and its parents into the agent's context.
  `paper-check run` refuses to run below such a file unless `--allow-claude-md` is given.
- Prompts contain no examples from the test cases.

## Limits

- LaTeX input only. For PDF-only papers a transcription step (page images → LaTeX with a vision model)
  would be needed; it is not part of this tool.
- Figures are not checked.
- Literature: the candidate models judge citations and novelty from memory (no internet), which fails for
  works newer than their training data; the refutation agents can look up bibliographic records (DOI,
  Crossref, arXiv), but not read the cited papers in full or query ADS.
- Results vary between runs (different findings from the same model, flipping refutation verdicts).
- Local models make arithmetic and reasoning mistakes, also in the "confirmed" findings. The report is a
  list of suspicions with evidence, to be checked by a human.
- Runtime: about 25 minutes for the candidates and 10–40 minutes for the refutation per paper on two A40
  GPUs with the default models.
