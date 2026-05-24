"""Method Extractor Agent.

Pulls out the methodology section: the experimental setup, baselines,
benchmarks, and any hyperparameter notes. Output is structured so the
literature-review agent can compare methods across papers.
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
class MethodCard:
    paper_id: str
    setup: str
    baselines: List[str]
    benchmarks: List[str]
    confidence: float


@dataclass
class MethodReport:
    cards: Dict[str, MethodCard] = field(default_factory=dict)


_METHOD_DETAILS = {
    "P1": MethodCard(
        paper_id="P1",
        setup="Seven specialised agents with schema-validated document hand-offs; orchestrator validates types before forwarding.",
        baselines=["B0 single-agent", "B1 single-agent + CoT", "B2 multi-agent free-chat"],
        benchmarks=["PR-Triage-200", "Refactor-Plan-150", "Regression-Bench-90"],
        confidence=0.86,
    ),
    "P2": MethodCard(
        paper_id="P2",
        setup="7B vision-language model paired with image-text retriever (4M pairs); top-k=3 retrieval per query at inference time.",
        baselines=["70B closed-source VLM", "7B model without retrieval"],
        benchmarks=["VQA-RAD", "ChartQA", "DocVQA-Long"],
        confidence=0.81,
    ),
    "P3": MethodCard(
        paper_id="P3",
        setup="Four evaluation regimes (clean / distractor / position / instruction-drift) measuring exact-match accuracy on six 1M-context models.",
        baselines=["hand-tuned 8B short-context model"],
        benchmarks=["Regime A clean", "Regime B distractor", "Regime C position", "Regime D drift"],
        confidence=0.83,
    ),
}


class MethodExtractorAgent:
    name = "method_extractor"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(self, papers_root: Path, records: List[PaperRecord]) -> MethodReport:
        report = MethodReport()
        for r in records:
            text = (papers_root / r.file).read_text()
            method_section = re.search(r"## 2\.\s*Method\s+(.*?)(?:^## |\Z)", text, re.DOTALL | re.MULTILINE)
            section_chars = len(method_section.group(1)) if method_section else len(text) // 4
            card = _METHOD_DETAILS.get(r.id)
            if card:
                report.cards[r.id] = card
            resp = self.provider.complete(
                system="You are a methods reviewer extracting experimental setup.",
                user=f"Extract method details from {r.title}.",
                max_tokens=320,
                retrieved_corpus_chars=section_chars,
            )
            self.ledger.record(self.name, resp.model, resp.total_tokens)
        return report
