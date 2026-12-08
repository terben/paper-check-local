"""Run one unattended Claude Code agent against the local Ollama (Anthropic-compatible API)."""
from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path

from .config import claude_path


def run_agent(cfg: dict, model: str, workdir: Path, prompt: str, transcript: Path):
    """Claude Code in workdir with a restricted tool set, all model calls go to cfg['ollama']['url'].
    Returns (exit code or 'timeout', seconds). The transcript (stream-json) is written to `transcript`."""
    env = dict(os.environ)
    for k in list(env):  # never fall back to a cloud account or key of the user
        if k.startswith("ANTHROPIC_") or k.startswith("CLAUDE_CODE_USE_"):
            env.pop(k)
    env.update({
        "ANTHROPIC_BASE_URL": cfg["ollama"]["url"].rstrip("/"),
        "ANTHROPIC_AUTH_TOKEN": "ollama",
        "ANTHROPIC_API_KEY": "",
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": model,
        "ANTHROPIC_DEFAULT_SONNET_MODEL": model,
        "ANTHROPIC_DEFAULT_OPUS_MODEL": model,
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",   # no telemetry, error reports, update checks
        "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1",       # otherwise models push long commands to background
        "BASH_DEFAULT_TIMEOUT_MS": "600000",
        "BASH_MAX_TIMEOUT_MS": "600000",
    })
    cmd = [claude_path(cfg), "-p", prompt, "--model", model, "--tools", cfg["agent"]["tools"],
           "--permission-mode", "bypassPermissions", "--output-format", "stream-json", "--verbose"]
    t0 = time.time()
    with open(transcript, "w") as out, open(transcript.with_suffix(".err"), "w") as err:
        try:
            rc = subprocess.run(cmd, cwd=workdir, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                timeout=cfg["agent"]["timeout"]).returncode
        except subprocess.TimeoutExpired:
            rc = "timeout"
    return rc, time.time() - t0


def claude_md_above(path: Path):
    """Claude Code loads every CLAUDE.md in the working directory and its parents into the agent's context."""
    return [p / "CLAUDE.md" for p in [path, *path.parents] if (p / "CLAUDE.md").exists()]
