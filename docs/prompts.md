# Prompts

The pipeline uses four prompts. They are plain text files in
[`src/papercheck/prompts/`](../src/papercheck/prompts/) and can be replaced without touching the code.

| File | Stage | Given to | Task |
|---|---|---|---|
| [`review.txt`](../src/papercheck/prompts/review.txt) | 1. Candidates | every candidate model, in one chat call, followed by the whole paper | referee-style error check of the whole paper: equations, tables, numbers in the text, internal consistency, citations, novelty, other errors; a fixed Markdown report with findings F1, F2, … |
| [`recompute.txt`](../src/papercheck/prompts/recompute.txt) | 1. Candidates | the recompute agent (Claude Code + Ollama model, Python), working on `paper.tex` | find every number that can be recomputed from other information in the paper, recompute it with saved scripts, report disagreements beyond the quoted precision in `review.md` |
| [`merge.txt`](../src/papercheck/prompts/merge.txt) | 2. Merge | the merge model, followed by all findings with IDs | group findings that describe the same underlying problem; JSON output |
| [`session_note.txt`](../src/papercheck/prompts/session_note.txt) | 1. Candidates | appended to `review.txt` in every candidate call | tells the model that it has no internet, no code execution and no file creation in this session, that it must not claim lookups, and that cited works it does not know may be newer than its training data |
| [`refute.txt`](../src/papercheck/prompts/refute.txt) | 3. Refutation | one agent per group, working on `paper.tex` and `candidate.md` | try to refute the suspicion, recompute the place in the paper independently, write one verdict per distinct claim to `verdict.md` |

Why `session_note.txt`: without it, local models answered the questions of `review.txt` about web
search and code execution with "yes" and invented lookups ("DOI not found on doi.org") to declare recent,
existing papers non-existent.

`review.txt` is the prompt that was also given to ChatGPT for the comparison in
[testcases.md](testcases.md) (uploaded together with the prepared .tex file in the web interface); its wording
about uploaded files and web search comes from there. In the pipeline it is followed by a note that no file
creation is available and by the paper in a ```` ```latex ```` block.

The rules in `refute.txt` came from the measurements: judge every distinct claim separately; refute only
with evidence (a quotation or a computation), otherwise "unclear"; recompute the questioned place yourself
instead of checking the reviewer's arithmetic; values quoted from other papers cannot be checked without
them unless looked up ("unclear"); never declare a cited work non-existent from memory; a script that only
prints typed-in facts is no evidence. Without these rules the agent lost correct findings by inventing explanations and
confirmed reviewers' wrong arguments.

## Adapting the prompts

### How

```bash
mkdir ~/my-prompts
cp src/papercheck/prompts/review.txt ~/my-prompts/     # copy only the prompts you want to change
$EDITOR ~/my-prompts/review.txt
```

```toml
# in your configuration
[prompts]
dir = "~/my-prompts"
```

Files missing in `prompts.dir` are taken from the package. The placeholder `{python}` is replaced by the agents' Python
interpreter in every prompt, and `{network}` in `refute.txt` by the rules for internet use and literature
claims, which depend on `agent.allow_network` (texts in `src/papercheck/pipeline.py`, `NETWORK_ON`/`NETWORK_OFF`).

### What you must keep (the code depends on it)

| Prompt | Fixed parts |
|---|---|
| `review.txt` | each finding starts with a heading `### F<n>` (findings are cut at these headings and at the next `#`/`##` heading); the whole review in one Markdown code block, or as the plain answer |
| `recompute.txt` | the result is written to `review.md` in the agent's directory, with findings as `### F<n>`; the paper is `paper.tex` |
| `merge.txt` | JSON `{"groups": [{"ids": [...], "title": "..."}]}` with the IDs as given (the code enforces the schema) |
| `session_note.txt` | nothing; it may be empty |
| `refute.txt` | input files `paper.tex` and `candidate.md`; output `verdict.md` with one block per claim, each starting with `# Verdict` and containing the lines `- Verdict: confirmed \| refuted \| unclear`, `- Severity: …` and `- Reason for verdict: …` (used for sorting and for the list of refuted candidates); the other fields are copied into the report as written |

The input description (comments `% Eq. (n)` etc., bibliography included) matches what
`paper-check prepare` produces. If you run the pipeline on files prepared differently, adapt that paragraph.

### What is worth adapting

- **Field.** The prompts say "astronomy paper". For another field, change that and the list of checks in
  `review.txt` and `recompute.txt` to what matters there (e.g. statistical tests and sample sizes, units
  and dimensional analysis, chemical equations). Also change the Python packages the agents are told about,
  and install them in the agents' Python (`agent.python`).
- **Focus.** If you only care about some kinds of errors (for example equations and tables before a
  submission), shorten the list in `review.txt`. Fewer tasks per call usually means more careful checks.
  To leave out citation and novelty checks, also tell `refute.txt` to refute such claims.
- **What counts as an error.** `review.txt` excludes style, language and wishes for more analysis, and
  `refute.txt` refutes them. If you want language errors or unclear presentation reported, change both;
  otherwise the refutation will remove them.
- **Strictness of the refutation.** The current rules prefer "unclear" over a confident verdict. If too
  many correct findings end up as "unclear" or "refuted" in your use, look at the agent's reasons in
  `refute/Gnn/verdict.md` before changing the rules, and change one rule at a time.
- **Language of the report.** The findings follow the language of the prompts. To get them in another
  language, add an instruction to `review.txt`, `recompute.txt` and `refute.txt` (keep the field names
  `Verdict`, `Severity`, `Reason for verdict` in English, see above).

### What to avoid

- **No examples taken from the paper you check, or from known errors.** An example in a prompt draws the
  models' attention to that kind of problem and makes them report it where it does not exist; a hint at a
  known error makes a test worthless. Keep instructions general.
- **No very long prompts.** Every candidate call already contains the whole paper; local models follow
  short, concrete rules better than long lists.
- **Do not ask the candidate models to be brief.** Their findings are filtered afterwards; missing a real
  error is worse than reporting a doubtful one.

### Check the effect

Prompt changes have large and sometimes surprising effects, and the results of local models vary from
run to run. Before relying on a changed prompt, run the test cases (`paper-check testcases`, see
[testcases.md](testcases.md)), including the unchanged control paper_D for false alarms, if possible more
than once, and compare with the answer key and with `testcases/results/`.
