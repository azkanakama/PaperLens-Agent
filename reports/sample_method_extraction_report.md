# Sample Method Extraction Report

| Paper | Setup | Baselines | Benchmarks | Confidence |
| ----- | ----- | --------- | ---------- | ---------- |
| [P1]  | Seven specialised agents with schema-validated document hand-offs; orchestrator validates types before forwarding. | B0 single-agent · B1 +CoT · B2 free-chat multi-agent | PR-Triage-200 · Refactor-Plan-150 · Regression-Bench-90 | 0.86 |
| [P2]  | 7B vision-language model paired with 4M-pair image-text retriever; top-k=3 retrieval per query. | 70B closed-source VLM · 7B without retrieval | VQA-RAD · ChartQA · DocVQA-Long | 0.81 |
| [P3]  | Four evaluation regimes (clean / distractor / position / drift) on six 1M-context models. | hand-tuned 8B short-context | Regime A / B / C / D | 0.83 |

## Method-level deltas

- **[P1] vs [P2]** — different problem domains, but both succeed by
  imposing structure on context. P1 uses typed hand-offs; P2 uses
  retrieval discipline.
- **[P3] vs [P1]** — P3's regime D (instruction drift) directly stresses
  the assumption in P1 that schema-validated hand-offs are sufficient
  to keep instructions stable across long pipelines.

## Reproducibility notes

- [P1] releases the seven-agent schemas under MIT.
- [P2] does not release the retrieval index; the 4M-pair corpus is
  described but not enumerated.
- [P3] releases the four regimes' construction code; the six evaluated
  models are listed by version hash.
