"""Paper Scout Agent.

Loads the corpus manifest, validates that each paper file exists, and
attaches lightweight bibliographic metadata so downstream agents can cite
papers by stable IDs (P1, P2, ...).
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import List

from llm_provider import LLMProvider
from token_tracker import TokenLedger


@dataclass
class PaperRecord:
    id: str
    title: str
    year: int
    venue: str
    file: str
    tags: List[str]
    char_count: int


class PaperScoutAgent:
    name = "paper_scout"

    def __init__(self, provider: LLMProvider, ledger: TokenLedger) -> None:
        self.provider = provider
        self.ledger = ledger

    def run(self, manifest_path: Path, papers_root: Path) -> List[PaperRecord]:
        manifest = json.loads(manifest_path.read_text())
        records: List[PaperRecord] = []
        for entry in manifest["papers"]:
            full = papers_root / entry["file"]
            text = full.read_text()
            records.append(
                PaperRecord(
                    id=entry["id"],
                    title=entry["title"],
                    year=entry["year"],
                    venue=entry["venue"],
                    file=entry["file"],
                    tags=entry["tags"],
                    char_count=len(text),
                )
            )
            resp = self.provider.complete(
                system="You are a research librarian indexing the corpus.",
                user=f"Catalogue {entry['title']} for the literature review.",
                max_tokens=200,
                retrieved_corpus_chars=len(text),
            )
            self.ledger.record(self.name, resp.model, resp.total_tokens)
        return records
