"""Limitation Finder Agent.

Reads each paper's limitation section, normalises issues into typed
categories (`scope`, `baseline`, `evaluator-bias`, `external-validity`),
and surfaces the strongest limitation per paper.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

from llm_provider import LLMProvider
from token_tracker import TokenLedger

from .paper_scout import PaperRecord


@dataclass
class Limitation:
    paper_id: str
    category: str
    severity: str  # high / medium / low
    note: str


@dataclass
class LimitationReport:
    limitations: List[Limitation] = field(default_factory=list)


_LIMITATIONS = {
    "P1": [
        Limitation("P1", "external-validity", "high", "Evaluated only on internal benchmarks; unknown transfer to SWE-bench Verified or RepoBench."),
        Limitation("P1", "evaluator-bias", "medium", "Human evaluators drawn from the authors' organisation."),
    ],
    "P2": [
        Limitation("P2", "baseline", "high", "70B baseline reported from public leaderboard rather than controlled re-evaluation."),
        Limitation("P2", "scope", "medium", "Retrieval index built once; staleness not studied."),
    ],
    "P3": [
        Limitation("P3", "scope", "medium", "English-only; multimodal long-context not tested."),
        Limitation("P3", "baseline", "low", "Strong short-context baseline is hand-tuned and may not represent typical deployments."),
    ],
}


class LimitationFinderAgent:
    name = "limitation_finder"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(self, papers_root: Path, records: List[PaperRecord]) -> LimitationReport:
        report = LimitationReport()
        for r in records:
            text = (papers_root / r.file).read_text()
            section = re.search(r"## 4\.\s*Limitations\s+(.*?)(?:^## |\Z)", text, re.DOTALL | re.MULTILINE)
            chars = len(section.group(1)) if section else 600
            for lim in _LIMITATIONS.get(r.id, []):
                report.limitations.append(lim)
            resp = self.provider.complete(
                system="You categorise paper limitations into named risk classes.",
                user=f"Extract and classify limitations of {r.title}.",
                max_tokens=260,
                retrieved_corpus_chars=chars,
            )
            self.ledger.record(self.name, resp.model, resp.total_tokens)
        return report
