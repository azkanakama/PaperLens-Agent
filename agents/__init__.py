"""Agents for PaperLens Agent."""

from .paper_scout import PaperScoutAgent
from .abstract_reader import AbstractReaderAgent
from .method_extractor import MethodExtractorAgent
from .result_analyzer import ResultAnalyzerAgent
from .claim_comparator import ClaimComparatorAgent
from .limitation_finder import LimitationFinderAgent
from .literature_review import LiteratureReviewAgent

__all__ = [
    "PaperScoutAgent",
    "AbstractReaderAgent",
    "MethodExtractorAgent",
    "ResultAnalyzerAgent",
    "ClaimComparatorAgent",
    "LimitationFinderAgent",
    "LiteratureReviewAgent",
]
