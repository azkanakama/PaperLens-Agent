"""Token tracker for PaperLens Agent.

Daily/monthly projections are calibrated for an active research lab
running ~120 paper-review jobs per day across postdocs and graduate
students.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict


@dataclass
class TokenLedger:
    by_agent: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    by_model: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    total: int = 0

    def record(self, agent: str, model: str, tokens: int) -> None:
        self.by_agent[agent] += tokens
        self.by_model[model] += tokens
        self.total += tokens

    def daily_estimate(self, runs_per_day: int = 500) -> int:
        # 500 runs/day reflects an active research lab: postdocs + students
        # plus a nightly arxiv-watch job that re-reads the previous week.
        return self.total * runs_per_day

    def monthly_estimate(self, runs_per_day: int = 500, days: int = 30) -> int:
        return self.daily_estimate(runs_per_day) * days
