# paper-check-local

Error check of astronomy papers in LaTeX with **local** language models: the paper is processed only by
models on your machine. Meant for manuscripts that must stay confidential (drafts, papers under review).
By default, the agents may look up cited works on the internet (bibliographic data only); one setting
switches all network access of the agents off (see [Security note](#security-note)).

The tool reads the LaTeX source and reports suspected errors in equations, tables, numbers in the
text, internal consistency, citations and novelty claims, each with location, quotation, evidence and a
proposed correction, in a referee-style Markdown report. Several local models (served by
[Ollama](https://ollama.com)) review the whole paper; an agent recomputes tables and numbers with Python;
the findings are merged, and each one is then checked by an agent that tries to refute it with
computations. Only what survives is reported as confirmed. The instructions the models get are four plain
text prompts in [`src/papercheck/prompts/`](src/papercheck/prompts/) that you can replace with your own
([docs/prompts.md](docs/prompts.md)).

**How good is it?** On four public test papers with 24 planted errors it confirms 18, against 22 for
ChatGPT 6.2 with the same prompt, with a few false or debatable findings per paper. All runs, reports and
the answer key are in this repository, so you can see the strengths and limits on real examples:
[docs/testcases.md](docs/testcases.md).

> Treat the report as a list of well-documented suspicions, not as a verdict. Local models make mistakes,
> also in findings marked "confirmed". Check every finding yourself.

## Requirements

- Linux or macOS with enough GPU memory for the models. The default configuration was measured on two
  NVIDIA A40 (92 GB in total); smaller models can be configured (see [configuration](docs/configuration.md)).
- [Ollama](https://ollama.com) with the models you configure, by default `gpt-oss:120b`, `qwen3.6:35b-coding`
  and `gemma4:31b` in variants with 128k context (see [configuration](docs/configuration.md#models)).
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (`claude` command). It is used only as the
  agent harness for the recompute and refutation agents; all its model calls go to your local Ollama
  through Ollama's Anthropic-compatible API. No Anthropic account is needed.
- [uv](https://docs.astral.sh/uv/) (installs Python ≥ 3.11 and the packages the agents use: numpy, scipy,
  sympy, astropy).
- For `agent.allow_network = false` (agents without any network): `bwrap` (bubblewrap) and `socat`.
- A LaTeX installation (pdflatex/latex, dvipdfmx) to determine the printed equation/table numbers, and
  `pdftotext` (poppler) for `--verify`. Without LaTeX the tool still works, but findings cannot cite
  equation numbers.

## Installation

```bash
git clone https://github.com/terben/paper-check-local
cd paper-check-local
uv sync
uv run paper-check --help
```

## Quick start

```bash
# 1. a configuration (all settings optional; at least the Ollama URL if not the default)
uv run paper-check config > ~/papercheck.toml
$EDITOR ~/papercheck.toml

# 2. prepare the paper: one file, comments removed, bibliography inlined, printed numbers annotated
#    (the paper directory must contain the .bbl, i.e. compile the paper once with bibtex before)
uv run paper-check prepare /path/to/paper/main.tex -o /path/to/check/paper.tex --verify

# 3. run the check (about 30-60 minutes with the default models)
uv run paper-check run /path/to/check/paper.tex -c ~/papercheck.toml -o /path/to/check/run

# result:
less /path/to/check/run/report.md
```

`run --prepare` does steps 2 and 3 in one go. An interrupted run resumes when started again with the
same output directory; `--stop-after candidates|merge|refute` stops after a stage.

**Do not put the run directory below a directory that contains a `CLAUDE.md`** (Claude Code would show it
to the agents); the tool refuses to start there.

## Output

`report.md`, in the format of a referee report:

```markdown
# Review of paper.tex

## Run information
- Candidate runs: gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k, recompute
- Groups after merging: 13; verdicts (one per distinct claim): confirmed 10, unclear 0, refuted 3
...
## Findings

### F1 (confirmed by the refutation agent)
- Found by: 3 of 4 candidate runs (...); group G01
- Location: Eq. (15)
- Category: equation
- Severity: major
- Quote: `...`
- Problem: ...
- Evidence: check_eq15.py: ...
- Correction: ...
- Reason for verdict: ...

### F7 (not decided)
...

## Refuted candidates
- G06 (1 of 4 runs): Self-referential threshold in Eq. (16) — <reason>
```

Next to it, the run directory keeps every intermediate result: the candidate reviews, the grouping, and
for every group the refutation agent's verdict, its Python scripts and their output, and the full agent
transcript. See [docs/pipeline.md](docs/pipeline.md#run-directory).

## Documentation

- [docs/pipeline.md](docs/pipeline.md): what each stage does and why, confidentiality and safety, limits
- [docs/configuration.md](docs/configuration.md): all settings, choice of models
- [docs/prompts.md](docs/prompts.md): the four prompts the models get, and how to adapt them to your needs
- [docs/testcases.md](docs/testcases.md): the test papers, the answer key, measured results against ChatGPT

## Test cases

```bash
uv run paper-check testcases /some/dir/outside/this/repo
uv run paper-check run /some/dir/outside/this/repo/paper_D/paper_D.tex -c ~/papercheck.toml
```

downloads the four test papers from arXiv, plants the 24 test errors and prepares them. Compare your
report with `testcases/answer_key.md` and `testcases/results/`. **Keep the answer key away from the models
you test**: run outside this repository, without internet access for the agents.

## What is not implemented

- PDF input (only LaTeX), figure checks, reading cited papers in full or querying ADS (the agents can only
  look up bibliographic records: DOI, Crossref, arXiv).
- See [docs/pipeline.md](docs/pipeline.md#limits) for the measured weaknesses.

## Security note

The recompute and refutation agents run Claude Code with `bypassPermissions`: they can execute shell
commands as your user. They are instructed to work in their own directory, but nothing enforces that. Use
an account or container where this is acceptable.

With the default `agent.allow_network = true`, the refutation agents may contact doi.org, Crossref, arXiv
and similar services to check cited works; they are told to send only bibliographic data, which is an
instruction, not a guarantee. For confidential manuscripts set

```toml
[agent]
allow_network = false
```

Then every agent runs in a network namespace in which only the local Ollama server is reachable
(bubblewrap; tested). Details: [docs/pipeline.md](docs/pipeline.md#confidentiality-and-safety).

## Author and AI-assistance disclosure

Author: Thomas Erben.

This tool, its prompts, the test setup and this documentation were developed with substantial assistance
from Claude (Anthropic) in Claude Code, which wrote most of the code and text under the author's direction
and review. The test errors were planted and the evaluations were made with the same assistance; the
ChatGPT reference runs were done by the author through the ChatGPT web interface.

The test cases are built from public arXiv papers (arXiv 1204.4293, 1504.03187, 1109.1743, 0902.0619);
the papers are downloaded from arXiv at build time and are not redistributed here. The planted errors are
ours, not the authors'.

## License

MIT, see [LICENSE](LICENSE).
