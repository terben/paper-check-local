"""Minimal Ollama client (standard library only): streamed /api/chat, budget forcing, unloading."""
from __future__ import annotations

import json
import time
import urllib.request


class Ollama:
    def __init__(self, url: str, keep_alive: str = "10m"):
        self.url = url.rstrip("/")
        self.keep_alive = keep_alive

    def _post(self, path: str, obj: dict, timeout: float = 14400):
        req = urllib.request.Request(self.url + path, data=json.dumps(obj).encode(),
                                     headers={"Content-Type": "application/json"})
        return urllib.request.urlopen(req, timeout=timeout)

    def models(self) -> set[str]:
        with urllib.request.urlopen(self.url + "/api/tags", timeout=30) as r:
            return {m["name"] for m in json.load(r).get("models", [])}

    def check_models(self, names):
        have = self.models()
        missing = [n for n in names if n not in have and f"{n}:latest" not in have]
        if missing:
            raise SystemExit(f"Ollama at {self.url} does not have the model(s) {missing}; "
                             f"pull them or change the config")

    def unload_all(self):
        with urllib.request.urlopen(self.url + "/api/ps", timeout=30) as r:
            for m in json.load(r).get("models", []):
                self._post("/api/generate", {"model": m["name"], "keep_alive": 0}).read()
        time.sleep(3)

    def chat(self, model: str, user: str, think=True, num_predict: int = 40000, num_ctx: int = 0,
             fmt=None, think_budget: int = 0):
        """One streamed chat call with fresh context.
        Returns (answer, thinking, stats, wall_seconds). With think_budget > 0 the stream is closed once that many
        thinking chunks (about tokens) arrived before any answer; stats['done_reason'] is then 'think_budget'."""
        body = {"model": model, "messages": [{"role": "user", "content": user}], "stream": True, "think": think,
                "options": {"num_predict": num_predict, **({"num_ctx": num_ctx} if num_ctx else {})},
                "keep_alive": self.keep_alive}
        if fmt is not None:
            body["format"] = fmt
        t0 = time.time()
        thinking, content, final = [], [], {}
        with self._post("/api/chat", body) as r:
            for line in r:
                if not line.strip():
                    continue
                d = json.loads(line)
                msg = d.get("message") or {}
                if msg.get("thinking"):
                    thinking.append(msg["thinking"])
                    if think_budget and len(thinking) >= think_budget and not content:
                        final = {"done_reason": "think_budget", "eval_count": len(thinking)}
                        break
                if msg.get("content"):
                    content.append(msg["content"])
                if d.get("done"):
                    final = d
        stats = {k: final.get(k) for k in ("prompt_eval_count", "eval_count", "prompt_eval_duration",
                                           "eval_duration", "done_reason")}
        return "".join(content), "".join(thinking), stats, time.time() - t0

    def chat_budget_forced(self, model: str, user: str, think=True, num_predict: int = 40000, num_ctx: int = 0,
                           think_budget: int = 0):
        """Budget forcing: if the thinking exceeds think_budget, ask again without thinking and with the
        thinking so far given as the model's own notes. Returns like chat()."""
        answer, thinking, stats, wall = self.chat(model, user, think, num_predict, num_ctx,
                                                  think_budget=think_budget)
        if stats.get("done_reason") != "think_budget":
            return answer, thinking, stats, wall
        user2 = (f"{user}\n\nYOUR NOTES FROM A FIRST PASS OVER THIS PAPER (unfinished; continue from them, "
                 f"do not start over):\n\n{thinking}\n\nEND OF NOTES. Now write the complete review file as "
                 f"specified above, in one single Markdown code block. Report only problems you have actually "
                 f"checked.\n")
        answer, _, stats2, wall2 = self.chat(model, user2, False, num_predict, num_ctx)
        stats = {**stats2, "phase1_thinking_tokens": stats.get("eval_count"), "phase1_seconds": round(wall, 1)}
        return answer, thinking, stats, wall + wall2
