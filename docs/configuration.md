# Configuration

`paper-check run paper.tex -c my.toml` reads a TOML file. Every setting is optional; missing settings take
the defaults below, which are the configuration measured on the test cases. Unknown settings are an error
(to catch typos).

```bash
paper-check config > my.toml              # annotated example (= defaults)
paper-check config --show my.toml         # effective configuration
paper-check config --show -               # built-in defaults
```

## Settings

| Setting | Default | Meaning |
|---|---|---|
| `ollama.url` | `http://127.0.0.1:11434` | Ollama server |
| `ollama.allow_remote` | `false` | allow a server that is not on this machine (the paper then leaves the machine) |
| `ollama.keep_alive` | `"10m"` | how long Ollama keeps a model loaded after a call |
| `ollama.unload_between_stages` | `true` | unload all models before each stage, so that large models do not compete for GPU memory |
| `paths.runs_dir` | `"runs"` | run directories are `<runs_dir>/<paper file name>/` unless `run -o DIR` is given |
| `agent.claude` | `"claude"` | Claude Code executable (name in `PATH` or path) |
| `agent.python` | `""` | Python the agents use for their scripts; needs numpy, scipy, sympy, astropy. `""` = the interpreter paper-check runs with (the uv environment has these packages) |
| `agent.timeout` | `1800` | seconds per agent run |
| `agent.tools` | `"Bash,Read,Write,Edit,Glob,Grep"` | tools offered to the agents. Fewer tools make tool calls of local models more reliable |
| `agent.allow_network` | `true` | the refutation agents may look up cited works on the internet (doi.org, Crossref, arXiv; they are told to send only bibliographic data). `false`: agents run in a network namespace without any network except the local Ollama (needs `bwrap` and `socat`); literature claims then end as "unclear". See [pipeline.md](pipeline.md#confidentiality-and-safety) |
| `[[candidates]]` | see below | list of candidate models |
| `recompute.enabled` | `true` | run the recompute agent as an additional candidate |
| `recompute.model` | `"qwen3.6:35b-coding-128k"` | its model |
| `merge.model` | `"gpt-oss:120b-128k"` | model that groups the findings |
| `merge.think` | `"medium"` | its thinking setting |
| `merge.num_predict`, `merge.num_ctx` | `30000`, `0` | output limit; context length (0 = model default) |
| `refute.model` | `"qwen3.6:35b-coding-128k"` | refutation agent model |
| `refute.runs` | `1` | independent refutation runs per group; with > 1 a claim is confirmed only if all runs confirm |
| `refute.max_groups` | `0` | refute only the first N groups (0 = all); for quick tests |
| `prompts.dir` | `""` | directory with your own `review.txt`, `recompute.txt`, `merge.txt`, `refute.txt` (any subset; `{python}` is replaced by the agents' Python); see [prompts.md](prompts.md) |

Each `[[candidates]]` entry:

| Key | Default | Meaning |
|---|---|---|
| `model` | (required) | Ollama model name |
| `think` | `true` | `true`, `false`, or a level such as `"low"`, `"medium"`, `"high"` (gpt-oss) |
| `num_predict` | `40000` | maximum output tokens (thinking + answer) |
| `num_ctx` | `0` | context length; 0 = model default |
| `think_budget` | `0` | > 0: budget forcing after this many thinking tokens |

Default candidates:

```toml
[[candidates]]
model = "gpt-oss:120b-128k"
think = "high"

[[candidates]]
model = "qwen3.6:35b-coding-128k"
think = true

[[candidates]]
model = "gemma4:31b-128k"
think = true
```

## Models

- **Context length:** a prepared paper has 15–35k tokens; the review prompt plus a long thinking phase
  needs more than Ollama's default context. The `-128k` names above are local variants of the published
  models with a larger context, created with a two-line Modelfile:

  ```
  FROM gpt-oss:120b
  PARAMETER num_ctx 131072
  ```

  (`ollama create gpt-oss:120b-128k -f Modelfile`). Alternatively set `num_ctx` per candidate. The agents
  cannot pass `num_ctx`, so the agent models need such a variant (or a large `OLLAMA_CONTEXT_LENGTH` for
  the server).
- **Memory:** the defaults were run on 92 GB of GPU memory; gpt-oss:120b with 128k context needs about 61 GB.
  The pipeline unloads all models before each stage.
- **Agent models** must support tool calls through Ollama's Anthropic-compatible API. qwen3.6-coding works
  reliably; gpt-oss as an agent tends to skim and not compute.
- **Budget forcing** example for a model that thinks without end:

  ```toml
  [[candidates]]
  model = "qwen4:latest"
  think = true
  num_ctx = 131072
  think_budget = 25000
  ```
