"""Run one unattended Claude Code agent against the local Ollama (Anthropic-compatible API)."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlparse

from .config import claude_path


def run_agent(cfg: dict, model: str, workdir: Path, prompt: str, transcript: Path):
    """Claude Code in workdir with a restricted tool set, all model calls go to cfg['ollama']['url'].
    Returns (exit code or 'timeout', seconds). The transcript (stream-json) is written to `transcript`."""
    env = dict(os.environ)
    for k in list(env):  # never fall back to a cloud account or key of the user
        if k.startswith("ANTHROPIC_") or k.startswith("CLAUDE_CODE_USE_"):
            env.pop(k)
    env.update({
        "ANTHROPIC_BASE_URL": agent_base_url(cfg),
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
    bridge = None
    tmp = tempfile.TemporaryDirectory(prefix="papercheck-")
    try:
        if not cfg["agent"]["allow_network"]:
            cmd, bridge = isolate(cmd, cfg["ollama"]["url"], Path(tmp.name))
        with open(transcript, "w") as out, open(transcript.with_suffix(".err"), "w") as err:
            try:
                rc = subprocess.run(cmd, cwd=workdir, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                    timeout=cfg["agent"]["timeout"]).returncode
            except subprocess.TimeoutExpired:
                rc = "timeout"
    finally:
        if bridge:
            bridge.terminate()
        tmp.cleanup()
    return rc, time.time() - t0


def check_isolation_tools():
    missing = [t for t in ("bwrap", "socat") if not shutil.which(t)]
    if missing:
        raise SystemExit(f"agent.allow_network = false needs {' and '.join(missing)} (bubblewrap, socat)")


def isolate(cmd, ollama_url: str, tmpdir: Path):
    """Run cmd in a new network namespace (bubblewrap) without any network except a bridge to the local Ollama:
    inside, 127.0.0.1:<port> is forwarded through a Unix socket to the Ollama server outside. The file system
    stays as it is. Returns (wrapped command, bridge process)."""
    check_isolation_tools()
    u = urlparse(ollama_url)
    port = u.port or (443 if u.scheme == "https" else 80)
    sock = tmpdir / "ollama.sock"
    bridge = subprocess.Popen(["socat", f"UNIX-LISTEN:{sock},fork", f"TCP:{u.hostname}:{port}"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        if sock.exists():
            break
        time.sleep(0.1)
    inner = (f'socat TCP-LISTEN:{port},bind=127.0.0.1,fork,reuseaddr UNIX-CONNECT:"$0" & '
             'sleep 1; exec "$@"')
    wrapped = ["bwrap", "--bind", "/", "/", "--dev", "/dev", "--proc", "/proc", "--unshare-net",
               "--die-with-parent", "sh", "-c", inner, str(sock), *cmd]
    return wrapped, bridge


def agent_base_url(cfg: dict) -> str:
    url = cfg["ollama"]["url"].rstrip("/")
    if cfg["agent"]["allow_network"]:
        return url
    u = urlparse(url)
    port = u.port or (443 if u.scheme == "https" else 80)
    return f"http://127.0.0.1:{port}"  # the bridge inside the isolated namespace


def claude_md_above(path: Path):
    """Claude Code loads every CLAUDE.md in the working directory and its parents into the agent's context."""
    return [p / "CLAUDE.md" for p in [path, *path.parents] if (p / "CLAUDE.md").exists()]
