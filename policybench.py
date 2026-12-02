"""policybench — refuse to save a prompt when a canary regresses."""
from __future__ import annotations

from pathlib import Path


def run_canaries(prompt: str, canaries: list[dict], runner) -> list[dict]:
    if not prompt.strip():
        raise ValueError("prompt required")
    if len(canaries) < 1:
        raise ValueError("at least one canary required")
    results = []
    for canary in canaries:
        actual = runner(prompt, canary)
        results.append({"id": canary["id"], "expect": canary["expect"], "actual": actual, "ok": actual == canary["expect"]})
    return results


def save_prompt(path: Path, prompt: str, results: list[dict]) -> Path:
    failed = [item["id"] for item in results if not item["ok"]]
    if failed:
        raise RuntimeError("canary regression: " + ", ".join(failed))
    path.write_text(prompt, encoding="utf-8")
    return path
