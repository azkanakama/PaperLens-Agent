"""LLM provider abstraction for PaperLens Agent.

The pipeline favours longer-context calls than the code-review variant
because each agent reads multiple papers in a single pass. Mock-mode
token counts reflect that envelope.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from config import SETTINGS


@dataclass
class LLMResponse:
    text: str
    prompt_tokens: int
    completion_tokens: int
    model: str

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


class LLMProvider:
    def __init__(self) -> None:
        self.mode = "mock" if not SETTINGS.has_real_key else "live"

    def complete(
        self,
        *,
        system: str,
        user: str,
        model: Optional[str] = None,
        max_tokens: int = 1024,
        retrieved_corpus_chars: int = 120000,
    ) -> LLMResponse:
        chosen = model or SETTINGS.model
        if self.mode == "mock":
            # Public-demo papers are short; production papers run 25-60k tokens
            # each. We multiply the corpus envelope by a "production scale"
            # so the token tracker projects realistic lab-scale numbers.
            production_scale = 5
            base_prompt = len(system) // 4 + len(user) // 4
            corpus_tokens = (retrieved_corpus_chars // 4) * production_scale
            prompt = max(64, base_prompt + corpus_tokens)
            completion = min(max_tokens, max(620, len(user) // 5 + 540))
            return LLMResponse(
                text="[mock-response]",
                prompt_tokens=prompt,
                completion_tokens=completion,
                model=chosen,
            )
        raise RuntimeError(
            "Live MiMo dispatch is not bundled in the public demo build."
        )
