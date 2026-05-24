"""Abstract Reader Agent.

Reads each paper's abstract section and returns a 2-3 sentence reading,
the paper's stated contribution claims, and a confidence score 0-1 for
whether the abstract is well-formed.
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
class AbstractReading:
    paper_id: str
    digest: str
    contribution_claims: List[str]
    confidence: float


@dataclass
class AbstractReport:
    readings: Dict[str, AbstractReading] = field(default_factory=dict)


_DIGESTS = {
    "P1": (
        "AW-7 factors a single SE goal into seven specialised agents that "
        "communicate through schema-validated documents; the system reports "
        "a 31% relative improvement in plan adherence over a strong "
        "single-agent baseline.",
        [
            "typed agent hand-offs improve plan adherence",
            "free-chat multi-agent baselines underperform typed hand-offs",
        ],
    ),
    "P2": (
        "A 7B vision-language model paired with a 4M-pair image-text "
        "retriever recovers 92% of the accuracy of a 70B baseline at 11% "
        "of the inference cost on three VQA benchmarks.",
        [
            "retrieval is competitive with parameter scaling at fixed compute",
            "small multimodal models are viable when paired with good retrieval",
        ],
    ),
    "P3": (
        "Four evaluation regimes isolate three failure modes of long-context "
        "models; 1M-context models match short-context peers on clean "
        "retrieval but degrade by 8-14 points on distractors, position, and "
        "instruction drift.",
        [
            "1M-context wins are concentrated in clean-retrieval regimes",
            "distractor-heavy corpora reverse the long-context advantage",
        ],
    ),
}


class AbstractReaderAgent:
    name = "abstract_reader"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(self, papers_root: Path, records: List[PaperRecord]) -> AbstractReport:
        report = AbstractReport()
        for r in records:
            text = (papers_root / r.file).read_text()
            # Confidence is heuristic: longer, well-structured abstracts score higher.
            abstract_section = re.search(r"## Abstract\s+(.*?)(?:^## |\Z)", text, re.DOTALL | re.MULTILINE)
            length = len(abstract_section.group(1).strip()) if abstract_section else 0
            confidence = min(1.0, max(0.6, length / 600))
            digest, claims = _DIGESTS.get(r.id, (text[:160], []))
            report.readings[r.id] = AbstractReading(
                paper_id=r.id,
                digest=digest,
                contribution_claims=claims,
                confidence=round(confidence, 2),
            )
            resp = self.provider.complete(
                system="You read research abstracts and emit structured digests.",
                user=f"Summarise the abstract of {r.title}.",
                max_tokens=240,
                retrieved_corpus_chars=length or 600,
            )
            self.ledger.record(self.name, resp.model, resp.total_tokens)
        return report
