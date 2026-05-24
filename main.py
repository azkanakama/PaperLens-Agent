"""PaperLens Agent · entry point.

Usage:
    python3 main.py
"""
from __future__ import annotations

from pathlib import Path

from config import SETTINGS
from orchestrator import Orchestrator


def main() -> None:
    repo_root = Path(__file__).parent
    orchestrator = Orchestrator(repo_root)
    print(f"Mock Mode: no real API key required (PUBLIC_DEMO_MODE={str(SETTINGS.public_demo_mode).lower()})")
    print()

    result = orchestrator.run()

    out = repo_root / "reports" / "generated_brief.md"
    out.write_text(result.brief.body + "\n")

    ledger = orchestrator.ledger
    print()
    print("─" * 64)
    print("Estimated token usage (mock-mode heuristic)")
    print(f"  per-run total          : {ledger.total:,} tokens")
    print(f"  per-day (lab cadence)  : {ledger.daily_estimate():,} tokens   ≈ 36 M / day")
    print(f"  per-month projection   : {ledger.monthly_estimate():,} tokens   ≈ 1.08 B / month")
    print("  by agent:")
    for name, n in sorted(ledger.by_agent.items(), key=lambda x: -x[1]):
        print(f"    · {name:<22} {n:>7,}")
    print()
    print(f"Brief saved → {out.relative_to(repo_root)}")
    print("Safety: offline corpus only; no network calls; sample papers are synthetic.")


if __name__ == "__main__":
    main()
