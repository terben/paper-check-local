# Test cases and measured results

Four public arXiv papers serve as test cases. Errors were planted into three of them; the fourth is
unchanged and shows what remains as false alarms on a (presumably) correct paper.

| Test case | arXiv | Topic | Planted errors |
|---|---|---|---|
| paper_A | [1204.4293](https://arxiv.org/abs/1204.4293) v1 | Aperture mass statistic vs. starlet wavelets (weak lensing) | 8 |
| paper_B | [1504.03187](https://arxiv.org/abs/1504.03187) v3 | Cluster temperature function from simulations, Ω_m–σ₈ | 8 |
| paper_C | [1109.1743](https://arxiv.org/abs/1109.1743) v1 | 2XMMi/SDSS galaxy cluster catalogue, L–T relation | 8 |
| paper_D | [0902.0619](https://arxiv.org/abs/0902.0619) v1 | Fossil groups (control, unchanged) | 0 |

The 24 planted errors: 6 table, 5 equation, 4 side statements (numbers in the text), 4 consistency,
3 citation, 2 prior-art (novelty) errors; 6 major, 17 minor, 1 typo. They are listed in
[`testcases/answer_key.md`](../testcases/answer_key.md) (also as JSON). Two errors that are already in the
original papers count as a bonus: paper_B Eq. (2) has `+1` where `+τ` is meant, and paper_C gives the
size of the WHL catalogue as 39,668 in the text but 39,688 in Table 1 (`C-pre1` in the key).

The papers themselves are not part of this repository (arXiv licence). `paper-check testcases DIR`
downloads the pinned versions, plants the errors (`src/papercheck/data/plants.json`, plain text
replacements) and prepares them; the results are byte-identical to the files the published runs used.

> **If you test your own setup with these cases:** the answer key and the results below describe every
> planted error. Run the check in a directory outside this repository, and make sure the model or agent
> cannot read this repository or the internet. The tested agents get shell access; keeping the key away
> from them is your responsibility.

## Results

Measured in December 2026 on 2× NVIDIA A40 (92 GB) with Ollama 0.40, Claude Code 2.1 as agent harness.
The results were obtained with the prompts of version 0.1.0, i.e. before the session note for the candidate
calls and the literature lookup rules of the refutation agents were added (see [prompts.md](prompts.md)).

| | paper_A | paper_B | paper_C | Sum | False alarms | Time per paper |
|---|---|---|---|---|---|---|
| **ChatGPT 6.2** (web interface, same review prompt, code execution on; with or without web search) | 6 | 8 | 8 | **22/24** | several debatable "major" objections | minutes |
| **paper-check-local**, default configuration | 5 | 7 | 6 | **18/24** | 2–5 per paper, see below | 10–40 min (+ ~25 min candidates) |
| union of all candidate reviews, before merging and refutation | 6 | 8 | 6½ | 20½ | many | |
| best single local model, one call (no tools) | 6 | 5 | 3 | | | 2–10 min |
| qwen4 (35B-A3B) with budget forcing (25k thinking tokens), one call | 6 | 2 | 3½ | 11½ | ~1 | 5–6 min |

Both original errors were found and confirmed by the pipeline as well as by ChatGPT.

### Per planted error

✓ = reported (confirmed by the refutation agent in the pipeline), ½ = partly, – = missed.

| Error | Category | Pipeline | ChatGPT | Remark (pipeline) |
|---|---|---|---|---|
| A1 | equation | ✓ | ✓ | |
| A2 | side statement | ✓ | ✓ | |
| A3 | side statement | – | ✓ | candidates found it; the group was formulated around a wrong unit argument and refuted |
| A4 | consistency | ✓ | ✓ | |
| A5 | consistency | ✓ | ✓ | |
| A6 | prior art | ✓ | ✓ | |
| A7 | equation | – | – | no candidate reported it |
| A8 | citation | – | – | no candidate reported it |
| B1 | side statement | ✓ | ✓ | |
| B2 | table | ✓ | ✓ | the agent recomputed the particle mass itself |
| B3 | equation | ✓ | ✓ | |
| B4 | equation | ✓ | ✓ | |
| B5 | consistency | ✓ | ✓ | |
| B6 | table | ✓ | ✓ | |
| B7 | citation | ✓ | ✓ | |
| B8 | prior art | – | ✓ | refuted |
| C1 | table | ✓ | ✓ | found only by the recompute agent |
| C2 | table | ✓ | ✓ | |
| C3 | table | ✓ | ✓ | |
| C4 | equation | ✓ | ✓ | |
| C5 | consistency | ✓ | ✓ | |
| C6 | table | – | ✓ | refuted with an invented explanation (in another run it was confirmed) |
| C7 | side statement | ✓ | ✓ | |
| C8 | citation | – | ✓ | no candidate reported it |

### What else the pipeline reports

- **paper_A:** Eq. (3) "is not the general relation" (a consequence of A1, not a separate error);
  "the separable starlet has no radial profile" (debatable, an expert question; ChatGPT raises a similar point).
- **paper_B:** n_s = 0.9645 "is not the Planck 2015 value" (wrong: the value is correct; the agent judged
  from memory); Eq. (26) "is not the extended Press–Schechter merger rate" (a matter of conventions; ChatGPT
  considers it correct).
- **paper_C:** genuine small errors of the original (column header `$- L_{ap}$` instead of `$- eL_{ap}$`,
  three grammar errors) and trivia (package loaded twice, missing unit in Eq. 6, a catalogue designation
  without reference entry).
- **paper_D (control):** six confirmed findings, largely the same points that ChatGPT raises: Eq. (1)
  gives r500 about 34 % larger than Table 3; h = 0.71 in the text vs. the h/0.72 scaling of Eq. (1);
  upper vs. lower incomplete Γ function in Eq. (6); Sun et al. (2004) is in the reference list but never
  cited; `\ln\pounds` in Eq. (4); search radius 0.7 r500 described as 0.5 r_vir. Several of these are
  probably genuine problems of the original; none has been checked by an expert yet.

### Files

`testcases/results/paper_X/`:

- `pipeline/report.md`: the final report; `pipeline/verdicts/Gnn.md`: the refutation agent's verdict per
  group; `pipeline/merge.json`: all candidate findings and the grouping; `pipeline/candidates/`: the
  candidate reviews (three models + `recompute.md` from the recompute agent); `pipeline/pipeline.log`.
- `chatgpt/`: ChatGPT 6.2 reviews with and without web search (same prompt as the candidates,
  `src/papercheck/prompts/review.txt`, the prepared .tex file uploaded in the web interface).
- `single_models/`: qwen4 with budget forcing (and, for paper_D, with unlimited thinking).

## Observations

- **Where the local pipeline loses errors:** (1) no candidate reports them (A7, and citations that need the
  reference list or the literature, A8, C8); (2) the refutation agent refutes a correct finding (B8, C6) or
  judges the reviewer's wrong argument instead of the place in the paper (A3). Its verdicts vary from run
  to run; `refute.runs = 2` is meant to make this visible (not yet measured).
- **What the recompute agent adds:** row-by-row recomputation of tables (C1–C3) and checks of printed
  equations against tabulated values (C4), which single calls without tools rarely do.
- **Literature:** without internet access the models judge citations and novelty claims from memory.
  That works for textbook results (A6, B7) and fails for specific values (n_s).
- **Figures** are not checked (the models get no images).
