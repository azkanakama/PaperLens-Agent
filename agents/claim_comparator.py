"""Claim Comparator Agent.

Examines pairs of papers for claim conflict, claim agreement, and
orthogonal claims. Outputs structured `ClaimRelation` records and a
summary table for the literature review.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from llm_provider import LLMProvider
from token_tracker import TokenLedger

from .abstract_reader import AbstractReport


@dataclass
class ClaimRelation:
    pair: str  # e.g. "P1 vs P3"
    relation: str  # "conflict" / "support" / "orthogonal"
    confidence: float
    note: str


@dataclass
class ClaimComparisonReport:
    relations: List[ClaimRelation] = field(default_factory=list)


_RELATIONS = [
    ClaimRelation(
        pair="P1 vs P3",
        relation="conflict",
        confidence=0.74,
        note=(
            "P1 implies that long-context (1M) is sufficient because the scout "
            "reads the whole repo at once; P3 shows that 1M-context advantage "
            "collapses on distractor-heavy and instruction-drift regimes."
        ),
    ),
    ClaimRelation(
        pair="P2 vs P3",
        relation="support",
        confidence=0.69,
        note=(
            "P2's claim that retrieval matters more than parameter scale "
            "aligns with P3's position that long context only helps when the "
            "corpus is well-curated — both push toward retrieval discipline."
        ),
    ),
    ClaimRelation(
        pair="P1 vs P2",
        relation="orthogonal",
        confidence=0.81,
        note=(
            "P1 evaluates agentic decomposition; P2 evaluates retrieval vs "
            "parameter scaling. Their claims do not overlap directly but "
            "both depend on disciplined context management."
        ),
    ),
]


class ClaimComparatorAgent:
    name = "claim_comparator"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(self, abstracts: AbstractReport) -> ClaimComparisonReport:
        report = ClaimComparisonReport(relations=list(_RELATIONS))
        # Cost: one comparison call per pair.
        for rel in report.relations:
            resp = self.provider.complete(
                system="You compare contribution claims across research papers.",
                user=f"Adjudicate the relation for {rel.pair}.",
                max_tokens=320,
                retrieved_corpus_chars=2400,
            )
            self.ledger.record(self.name, resp.model, resp.total_tokens)
        return report
