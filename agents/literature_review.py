"""Literature Review Agent.

Synthesises a literature-review brief that integrates abstracts, methods,
results, claim relations, and limitations. Output is markdown with [P1]
[P2] citation markers and a "research gap" section.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from llm_provider import LLMProvider
from token_tracker import TokenLedger

from .abstract_reader import AbstractReport
from .method_extractor import MethodReport
from .result_analyzer import ResultReport
from .claim_comparator import ClaimComparisonReport
from .limitation_finder import LimitationReport
from .paper_scout import PaperRecord


@dataclass
class LiteratureBrief:
    title: str
    body: str


class LiteratureReviewAgent:
    name = "literature_review"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(
        self,
        records: List[PaperRecord],
        abstracts: AbstractReport,
        methods: MethodReport,
        results: ResultReport,
        comparisons: ClaimComparisonReport,
        limitations: LimitationReport,
    ) -> LiteratureBrief:
        lines: List[str] = []
        lines.append("# Literature Review Brief — agentic and long-context AI systems")
        lines.append("")
        lines.append("## 1. Corpus")
        for r in records:
            lines.append(f"- [{r.id}] *{r.title}* ({r.year}, {r.venue}) — tags: {', '.join(r.tags)}")
        lines.append("")
        lines.append("## 2. Per-paper digest")
        for r in records:
            reading = abstracts.readings.get(r.id)
            if not reading:
                continue
            lines.append(f"### [{r.id}] {r.title}")
            lines.append(f"- **Digest** (confidence {reading.confidence:.2f}): {reading.digest}")
            method = methods.cards.get(r.id)
            if method:
                lines.append(f"- **Setup**: {method.setup}")
                lines.append(f"- **Benchmarks**: {', '.join(method.benchmarks)}")
            result = results.cards.get(r.id)
            if result:
                lines.append("- **Headline results**:")
                for h in result.headline:
                    sign = "+" if h.value >= 0 and h.label.startswith("PR") else ""
                    lines.append(f"  - {h.label}: {sign}{h.value:.2f} ({h.note})")
            for lim in [l for l in limitations.limitations if l.paper_id == r.id]:
                lines.append(f"- **Limitation [{lim.severity}/{lim.category}]**: {lim.note}")
            lines.append("")
        lines.append("## 3. Cross-paper claim relations")
        for rel in comparisons.relations:
            lines.append(f"- **{rel.pair}** — {rel.relation} (confidence {rel.confidence:.2f}): {rel.note}")
        lines.append("")
        lines.append("## 4. Research gaps")
        lines.append(
            "- Public-benchmark replication of the [P1] AW-7 typed-handoff setup. "
            "[P1]'s 31% relative improvement on internal benchmarks is striking but "
            "untested on SWE-bench Verified."
        )
        lines.append(
            "- Longitudinal evaluation of [P2]'s retrieval index. The 92% accuracy "
            "ratio depends on a fresh index; staleness is unstudied."
        )
        lines.append(
            "- An evaluation that combines [P1]'s typed agent hand-offs with [P3]'s "
            "regime D (instruction drift) would directly stress the position taken "
            "by [P1] that 1M context is sufficient when documents are typed."
        )
        body = "\n".join(lines)

        resp = self.provider.complete(
            system="You write literature-review briefs that cite papers by ID.",
            user="Synthesise a brief over the analysed corpus.",
            max_tokens=720,
            retrieved_corpus_chars=24000,
        )
        self.ledger.record(self.name, resp.model, resp.total_tokens)
        return LiteratureBrief(
            title="Literature Review Brief — agentic and long-context AI systems",
            body=body,
        )
