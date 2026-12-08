"""Configuration: defaults, TOML file, validation.

All settings have defaults (the configuration measured on the test cases, see docs/testcases.md);
a TOML file only needs the values that differ. See config.example.toml and docs/configuration.md.
"""
from __future__ import annotations

import copy
import shutil
import sys
import tomllib
from pathlib import Path
from urllib.parse import urlparse

DEFAULTS: dict = {
    "ollama": {
        "url": "http://127.0.0.1:11434",
        "allow_remote": False,        # refuse non-loopback Ollama URLs (confidential papers stay local)
        "keep_alive": "10m",
        "unload_between_stages": True,  # unload all models before each stage (large models do not fit together)
    },
    "paths": {
        "runs_dir": "runs",           # one sub-directory per paper check
    },
    "agent": {
        "claude": "claude",           # Claude Code executable (used as agent harness against Ollama)
        "python": "",                 # interpreter the agents use for their scripts; "" = this interpreter
        "timeout": 1800,              # seconds per agent run
        "tools": "Bash,Read,Write,Edit,Glob,Grep",
        "allow_network": True,        # agents may look up cited works (DOI, Crossref, arXiv); false = sandboxed, no network
    },
    "candidates": [
        {"model": "gpt-oss:120b-128k", "think": "high", "num_predict": 40000, "num_ctx": 0, "think_budget": 0},
        {"model": "qwen3.6:35b-coding-128k", "think": True, "num_predict": 40000, "num_ctx": 0, "think_budget": 0},
        {"model": "gemma4:31b-128k", "think": True, "num_predict": 40000, "num_ctx": 0, "think_budget": 0},
    ],
    "recompute": {
        "enabled": True,
        "model": "qwen3.6:35b-coding-128k",
    },
    "merge": {
        "model": "gpt-oss:120b-128k",
        "think": "medium",
        "num_predict": 30000,
        "num_ctx": 0,
    },
    "refute": {
        "model": "qwen3.6:35b-coding-128k",
        "runs": 1,                    # independent refutation runs per group; >1: confirmed only if all runs confirm
        "max_groups": 0,              # 0 = all
    },
    "prompts": {
        "dir": "",                    # directory with replacement prompt files (review/recompute/merge/refute.txt)
    },
}

CANDIDATE_DEFAULTS = {"think": True, "num_predict": 40000, "num_ctx": 0, "think_budget": 0}


def _merge(base: dict, over: dict, where: str = "") -> dict:
    out = copy.deepcopy(base)
    for k, v in over.items():
        if k not in base:
            raise SystemExit(f"config: unknown setting '{where}{k}'")
        if isinstance(base[k], dict):
            if not isinstance(v, dict):
                raise SystemExit(f"config: '{where}{k}' must be a table")
            out[k] = _merge(base[k], v, f"{where}{k}.")
        else:
            out[k] = v
    return out


def load(path: str | Path | None) -> dict:
    user = {}
    if path:
        with open(path, "rb") as f:
            user = tomllib.load(f)
    cfg = _merge(DEFAULTS, user)
    cands = []
    for c in cfg["candidates"]:
        if "model" not in c:
            raise SystemExit("config: every [[candidates]] entry needs 'model'")
        unknown = set(c) - set(CANDIDATE_DEFAULTS) - {"model"}
        if unknown:
            raise SystemExit(f"config: unknown candidate setting(s) {sorted(unknown)}")
        cands.append({**CANDIDATE_DEFAULTS, **c})
    cfg["candidates"] = cands
    validate(cfg)
    return cfg


def validate(cfg: dict):
    host = urlparse(cfg["ollama"]["url"]).hostname or ""
    if host not in ("127.0.0.1", "localhost", "::1") and not cfg["ollama"]["allow_remote"]:
        raise SystemExit(f"config: Ollama URL {cfg['ollama']['url']} is not on this machine. The paper would leave "
                         f"the machine. Set ollama.allow_remote = true if that is intended.")
    if cfg["refute"]["runs"] < 1:
        raise SystemExit("config: refute.runs must be >= 1")
    if not cfg["candidates"] and not cfg["recompute"]["enabled"]:
        raise SystemExit("config: no candidate runs configured")


def agent_python(cfg: dict) -> str:
    return cfg["agent"]["python"] or sys.executable


def claude_path(cfg: dict) -> str:
    p = shutil.which(cfg["agent"]["claude"]) or str(Path(cfg["agent"]["claude"]).expanduser())
    if not Path(p).exists():
        raise SystemExit(f"Claude Code not found ('{cfg['agent']['claude']}'); set agent.claude in the config")
    return p
