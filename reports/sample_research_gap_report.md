# Sample Research Gap Report

> Pipeline output: explicit research gaps surfaced by the literature
> review pass. Each gap names the papers it is grounded in and the
> experiment that would close it.

## Gap 1 — Public-benchmark replication of typed agent hand-offs

- **Grounded in:** [P1]
- **Experiment:** Re-run AW-7 on SWE-bench Verified and RepoBench, then
  compare against B0/B1/B2 baselines using identical evaluator pools.
- **Why it matters:** [P1]'s 31% relative improvement is striking but
  reported on internal benchmarks only.

## Gap 2 — Retrieval-index staleness over time

- **Grounded in:** [P2]
- **Experiment:** Freeze [P2]'s retrieval index, then evaluate accuracy
  at week-1, week-4, week-12 against a rolling reference. Quantify the
  half-life of the 92% accuracy ratio.
- **Why it matters:** Production retrieval pipelines update weekly to
  monthly; a result that depends on a fresh index is operational rather
  than scientific.

## Gap 3 — Combined evaluation of agentic and long-context regimes

- **Grounded in:** [P1] × [P3]
- **Experiment:** Run [P1]'s AW-7 through [P3]'s four regimes (clean /
  distractor / position / drift). Measure plan adherence per regime.
- **Why it matters:** This is the highest-leverage missing experiment in
  the corpus. It directly tests whether typed hand-offs survive the
  failure modes that [P3] identified.

## Gap 4 — Multimodal long-context evaluation

- **Grounded in:** [P3]
- **Experiment:** Extend [P3]'s four regimes to multimodal inputs
  (image + text), then re-evaluate [P2]'s retrieval system in regime D.
- **Why it matters:** [P3] explicitly leaves multimodal out of scope;
  [P2] explicitly relies on retrieval. The two papers together motivate
  the experiment.
