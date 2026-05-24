# Literature Review Brief — agentic and long-context AI systems

## 1. Corpus
- [P1] *Agentic Workflows for Reliable Software Engineering Tasks* (2025, PracticalAI Systems Symposium) — tags: agents, software-engineering, evaluation
- [P2] *Multimodal Reasoning under Resource Constraints* (2025, Efficient Multimodal Models Workshop) — tags: multimodal, retrieval, efficiency
- [P3] *Long-Context Evaluation: When 1M Tokens Helps and When It Hurts* (2026, Long-Context Workshop) — tags: long-context, evaluation, 1M-context

## 2. Per-paper digest
### [P1] Agentic Workflows for Reliable Software Engineering Tasks
- **Digest** (confidence 0.79): AW-7 factors a single SE goal into seven specialised agents that communicate through schema-validated documents; the system reports a 31% relative improvement in plan adherence over a strong single-agent baseline.
- **Setup**: Seven specialised agents with schema-validated document hand-offs; orchestrator validates types before forwarding.
- **Benchmarks**: PR-Triage-200, Refactor-Plan-150, Regression-Bench-90
- **Headline results**:
  - PR-Triage AW-7 vs B2: +0.10 (0.63 vs 0.53)
  - Refactor-Plan AW-7 vs B2: 0.11 (0.61 vs 0.50)
  - Regression-Bench AW-7 vs B2: 0.06 (0.64 vs 0.58)
- **Limitation [high/external-validity]**: Evaluated only on internal benchmarks; unknown transfer to SWE-bench Verified or RepoBench.
- **Limitation [medium/evaluator-bias]**: Human evaluators drawn from the authors' organisation.

### [P2] Multimodal Reasoning under Resource Constraints
- **Digest** (confidence 0.60): A 7B vision-language model paired with a 4M-pair image-text retriever recovers 92% of the accuracy of a 70B baseline at 11% of the inference cost on three VQA benchmarks.
- **Setup**: 7B vision-language model paired with image-text retriever (4M pairs); top-k=3 retrieval per query at inference time.
- **Benchmarks**: VQA-RAD, ChartQA, DocVQA-Long
- **Headline results**:
  - Average accuracy vs 70B baseline: 0.92 (ratio of 7B+RAG to 70B)
  - Inference cost ratio: 0.11 (7B+RAG cost / 70B cost)
- **Limitation [high/baseline]**: 70B baseline reported from public leaderboard rather than controlled re-evaluation.
- **Limitation [medium/scope]**: Retrieval index built once; staleness not studied.

### [P3] Long-Context Evaluation: When 1M Tokens Helps and When It Hurts
- **Digest** (confidence 0.60): Four evaluation regimes isolate three failure modes of long-context models; 1M-context models match short-context peers on clean retrieval but degrade by 8-14 points on distractors, position, and instruction drift.
- **Setup**: Four evaluation regimes (clean / distractor / position / instruction-drift) measuring exact-match accuracy on six 1M-context models.
- **Benchmarks**: Regime A clean, Regime B distractor, Regime C position, Regime D drift
- **Headline results**:
  - Best 1M model on regime A: 1.04 (above strong short-context baseline)
  - Best 1M model on regime D: 0.86 (drift hurts long-context)
- **Limitation [medium/scope]**: English-only; multimodal long-context not tested.
- **Limitation [low/baseline]**: Strong short-context baseline is hand-tuned and may not represent typical deployments.

## 3. Cross-paper claim relations
- **P1 vs P3** — conflict (confidence 0.74): P1 implies that long-context (1M) is sufficient because the scout reads the whole repo at once; P3 shows that 1M-context advantage collapses on distractor-heavy and instruction-drift regimes.
- **P2 vs P3** — support (confidence 0.69): P2's claim that retrieval matters more than parameter scale aligns with P3's position that long context only helps when the corpus is well-curated — both push toward retrieval discipline.
- **P1 vs P2** — orthogonal (confidence 0.81): P1 evaluates agentic decomposition; P2 evaluates retrieval vs parameter scaling. Their claims do not overlap directly but both depend on disciplined context management.

## 4. Research gaps
- Public-benchmark replication of the [P1] AW-7 typed-handoff setup. [P1]'s 31% relative improvement on internal benchmarks is striking but untested on SWE-bench Verified.
- Longitudinal evaluation of [P2]'s retrieval index. The 92% accuracy ratio depends on a fresh index; staleness is unstudied.
- An evaluation that combines [P1]'s typed agent hand-offs with [P3]'s regime D (instruction drift) would directly stress the position taken by [P1] that 1M context is sufficient when documents are typed.
