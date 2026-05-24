# Sample Paper Summary

> Pipeline: PaperLens Agent · pass: abstract_reader → method_extractor → result_analyzer
> Confidence band: 0.78 - 0.86 across the corpus.

## [P1] Agentic Workflows for Reliable Software Engineering Tasks (2025)

- **Digest** *(confidence 0.84)*: AW-7 factors a single SE goal into seven
  specialised agents communicating through schema-validated documents.
  Reports a 31% relative improvement in plan adherence over a strong
  single-agent baseline.
- **Headline numbers**:
  - PR-Triage AW-7 0.63 vs B2 0.53
  - Refactor-Plan AW-7 0.61 vs B2 0.50
  - Regression-Bench AW-7 0.64 vs B2 0.58
- **Confidence concerns**: internal benchmarks only; human evaluators
  share institutional priors with the authors.

## [P2] Multimodal Reasoning under Resource Constraints (2025)

- **Digest** *(confidence 0.78)*: 7B vision-language model with retrieval
  recovers 92% of the 70B baseline's accuracy at 11% of inference cost.
- **Headline numbers**:
  - Average accuracy ratio (7B+RAG) / (70B): 0.92
  - Inference cost ratio (7B+RAG) / (70B): 0.11
- **Confidence concerns**: 70B baseline reported from public leaderboard,
  not controlled re-evaluation; retrieval index staleness unstudied.

## [P3] Long-Context Evaluation: When 1M Tokens Helps and When It Hurts (2026)

- **Digest** *(confidence 0.82)*: Four evaluation regimes isolate three
  failure modes; 1M-context models match short-context peers on clean
  retrieval but degrade by 8-14 points on distractors, position, and
  instruction drift.
- **Headline numbers**:
  - Best 1M model regime A (clean): 1.04 (above strong baseline)
  - Best 1M model regime D (drift): 0.86 (clearly below baseline)
- **Confidence concerns**: English-only; multimodal long context
  unstudied; strong short-context baseline is hand-tuned.
