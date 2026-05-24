# Sample Literature Review Brief

> Topic: agentic and long-context AI systems
> Corpus: 3 papers · Pipeline: 7-agent PaperLens Agent

## 1. Corpus

- [P1] *Agentic Workflows for Reliable Software Engineering Tasks* (2025, PracticalAI Systems Symposium)
- [P2] *Multimodal Reasoning under Resource Constraints* (2025, Efficient Multimodal Models Workshop)
- [P3] *Long-Context Evaluation: When 1M Tokens Helps and When It Hurts* (2026, Long-Context Workshop)

## 2. Position summary

The three papers converge on a single high-level claim: **the way you
structure context matters more than how much context you have**. [P1]
operationalises the position via typed agent hand-offs. [P2] does so
through retrieval. [P3] gives the field a measurement that distinguishes
when scaling context helps and when it hurts.

## 3. Strongest cross-paper observation

[P3]'s regime decomposition is the most generative result in the corpus.
It gives a falsifiable apparatus that [P1] and [P2] can both be re-run
through. Specifically, regime D (instruction drift) is the natural test
for [P1]'s typed-handoff assumption: if drift survives schema validation,
the assumption is weaker than [P1] claims.

## 4. Research gaps

- Public-benchmark replication of [P1] AW-7 on SWE-bench Verified.
- Longitudinal evaluation of [P2]'s retrieval index over rolling weeks.
- A combined evaluation that runs [P1]'s typed agents through [P3]'s
  four regimes; this is the highest-leverage missing experiment.

## 5. Reading-order recommendation

For a researcher new to the topic: read in the order [P3] → [P1] → [P2].
[P3] gives you the measurement vocabulary, [P1] gives you a system that
benefits from disciplined context, [P2] gives you a system that
substitutes retrieval for scale.
