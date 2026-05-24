"""Orchestrator for PaperLens Agent.

Runs the seven-agent literature-review pipeline and prints an academic-
flavoured terminal output: confidence scores, [P1][P2] citation markers,
and per-section deltas.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List

from agents import (
    AbstractReaderAgent,
    ClaimComparatorAgent,
    LimitationFinderAgent,
    LiteratureReviewAgent,
    MethodExtractorAgent,
    PaperScoutAgent,
    ResultAnalyzerAgent,
)
from llm_provider import LLMProvider
from token_tracker import TokenLedger


@dataclass
class PipelineResult:
    records: list
    abstracts: object
    methods: object
    results: object
    comparisons: object
    limitations: object
    brief: object


def _conf(value: float) -> str:
    bar_len = int(value * 10)
    bar = "█" * bar_len + "░" * (10 - bar_len)
    return f"{bar} {value:.2f}"


class Orchestrator:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root
        self.provider = LLMProvider()
        self.ledger = TokenLedger()
        self.scout = PaperScoutAgent(self.provider, self.ledger)
        self.abstract_reader = AbstractReaderAgent(self.provider, self.ledger)
        self.method_extractor = MethodExtractorAgent(self.provider, self.ledger)
        self.result_analyzer = ResultAnalyzerAgent(self.provider, self.ledger)
        self.claim_comparator = ClaimComparatorAgent(self.provider, self.ledger)
        self.limitation_finder = LimitationFinderAgent(self.provider, self.ledger)
        self.literature_review = LiteratureReviewAgent(self.provider, self.ledger)

    def run(self) -> PipelineResult:
        manifest_path = self.repo_root / "data" / "sample_papers.json"
        papers_root = self.repo_root / "data" / "sample_papers"

        print("════════════════════════════════════════════════════════════════")
        print("  PaperLens Agent · literature review pipeline")
        print(f"  mode: {self.provider.mode}   topic: agentic and long-context AI systems")
        print("════════════════════════════════════════════════════════════════")
        print()

        print("§ 1  paper scout ─────────────────────────────────")
        records = self.scout.run(manifest_path, papers_root)
        for r in records:
            print(f"     [{r.id}] {r.year}  {r.title}")
            print(f"          venue={r.venue}   chars={r.char_count:,}   tags={', '.join(r.tags)}")

        print()
        print("§ 2  abstract reader ─────────────────────────────")
        abstracts = self.abstract_reader.run(papers_root, records)
        for r in records:
            reading = abstracts.readings[r.id]
            print(f"     [{r.id}] confidence {_conf(reading.confidence)}")
            print(f"          {reading.digest}")
            for claim in reading.contribution_claims:
                print(f"          · claim: {claim}")

        print()
        print("§ 3  method extractor ────────────────────────────")
        methods = self.method_extractor.run(papers_root, records)
        for r in records:
            card = methods.cards[r.id]
            print(f"     [{r.id}] confidence {_conf(card.confidence)}")
            print(f"          setup     : {card.setup}")
            print(f"          baselines : {', '.join(card.baselines)}")
            print(f"          benchmarks: {', '.join(card.benchmarks)}")

        print()
        print("§ 4  result analyzer ─────────────────────────────")
        results = self.result_analyzer.run(papers_root, records)
        for r in records:
            card = results.cards[r.id]
            print(f"     [{r.id}] confidence {_conf(card.confidence)}")
            for h in card.headline:
                print(f"          · {h.label:<40} {h.value:>+.2f}   ({h.note})")

        print()
        print("§ 5  claim comparator ────────────────────────────")
        comparisons = self.claim_comparator.run(abstracts)
        for rel in comparisons.relations:
            tag = {"conflict": "⚔", "support": "↔", "orthogonal": "⊥"}[rel.relation]
            print(f"     {tag} {rel.pair:<10} {rel.relation:<11} confidence {_conf(rel.confidence)}")
            print(f"          {rel.note}")

        print()
        print("§ 6  limitation finder ───────────────────────────")
        limitations = self.limitation_finder.run(papers_root, records)
        for lim in limitations.limitations:
            sev = {"high": "▲▲▲", "medium": "▲▲ ", "low": "▲  "}[lim.severity]
            print(f"     [{lim.paper_id}] {sev} {lim.category:<18} {lim.note}")

        print()
        print("§ 7  literature review synthesis ─────────────────")
        brief = self.literature_review.run(records, abstracts, methods, results, comparisons, limitations)
        print(f"     · {brief.title}")
        print(f"     · sections: 4   citations: {sum(brief.body.count('[' + r.id + ']') for r in records)}")

        return PipelineResult(records, abstracts, methods, results, comparisons, limitations, brief)
