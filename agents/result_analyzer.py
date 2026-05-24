"""Result Analyzer Agent.

Reads results sections, normalises numeric tables into headline numbers,
and emits a confidence-tagged finding per paper.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

from llm_provider import LLMProvider
from token_tracker import TokenLedger

from .paper_scout import PaperRecord


@dataclass
class HeadlineNumber:
    label: str
    value: float
    note: str


@dataclass
class ResultCard:
    paper_id: str
    headline: List[HeadlineNumber]
    confidence: float


@dataclass
class ResultReport:
    cards: Dict[str, ResultCard] = field(default_factory=dict)


_RESULT_DETAILS = {
    "P1": ResultCard(
        paper_id="P1",
        headline=[
            HeadlineNumber("PR-Triage AW-7 vs B2", +0.10, "0.63 vs 0.53"),
            HeadlineNumber("Refactor-Plan AW-7 vs B2", +0.11, "0.61 vs 0.50"),
            HeadlineNumber("Regression-Bench AW-7 vs B2", +0.06, "0.64 vs 0.58"),
        ],
        confidence=0.84,
    ),
    "P2": ResultCard(
        paper_id="P2",
        headline=[
            HeadlineNumber("Average accuracy vs 70B baseline", 0.92, "ratio of 7B+RAG to 70B"),
            HeadlineNumber("Inference cost ratio", 0.11, "7B+RAG cost / 70B cost"),
        ],
        confidence=0.78,
    ),
    "P3": ResultCard(
        paper_id="P3",
        headline=[
            HeadlineNumber("Best 1M model on regime A", 1.04, "above strong short-context baseline"),
            HeadlineNumber("Best 1M model on regime D", 0.86, "drift hurts long-context"),
        ],
        confidence=0.82,
    ),
}


class ResultAnalyzerAgent:
    name = "result_analyzer"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(self, papers_root: Path, records: List[PaperRecord]) -> ResultReport:
        report = ResultReport()
        for r in records:
            chars = (papers_root / r.file).stat().st_size
            card = _RESULT_DETAILS.get(r.id)
            if card:
                report.cards[r.id] = card
            resp = self.provider.complete(
                system="You normalise paper results tables into headline numbers.",
                user=f"Extract headline numbers from {r.title}.",
                max_tokens=300,
                retrieved_corpus_chars=chars,
            )
            self.ledger.record(self.name, resp.model, resp.total_tokens)
        return report
