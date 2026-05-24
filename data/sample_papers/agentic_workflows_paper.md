"""Sample paper: Agentic Workflows for Software Engineering."""

# Agentic Workflows for Reliable Software Engineering Tasks

**Authors:** Park, J.; Aliyev, R.; Tan, S. K.
**Venue:** Proc. of the 12th Symposium on Practical AI Systems, 2025.

## Abstract

We study how multi-agent decompositions affect reliability on long-horizon
software engineering tasks (PR triage, refactor planning, regression
analysis). Our pipeline factors a single high-level goal into seven
specialised agents and reports a 31% relative improvement in plan adherence
compared to a strong single-agent baseline. We argue that agent boundaries
should align with explicit document hand-offs rather than with role
metaphors borrowed from human organisations.

## 1. Introduction

Single-agent prompting collapses into "do everything" outputs once the
context grows beyond a single file. We propose document-typed hand-offs
between agents and evaluate on three internal benchmarks: PR-Triage-200,
Refactor-Plan-150, and Regression-Bench-90.

## 2. Method

Each agent receives an explicitly typed input document and must emit an
explicitly typed output document. The orchestrator validates the schema
before passing it on. We disable agent-to-agent free chat: the only
hand-off surface is the schema-validated artefact.

We compare three baselines:

- **B0** — single agent, no decomposition.
- **B1** — single agent with chain-of-thought scratchpad.
- **B2** — multi-agent with free-form messages.

Our system **AW-7** uses seven agents with typed hand-offs.

## 3. Results

| Setup | PR-Triage | Refactor-Plan | Regression-Bench |
| ----- | --------- | ------------- | ---------------- |
| B0    | 0.42      | 0.39          | 0.51             |
| B1    | 0.49      | 0.46          | 0.55             |
| B2    | 0.53      | 0.50          | 0.58             |
| AW-7  | 0.63      | 0.61          | 0.64             |

AW-7 wins on every benchmark by 7-11 absolute points over B2.

## 4. Limitations

We evaluate on internal benchmarks only; generalisation to public
software engineering benchmarks (SWE-bench Verified, RepoBench) is left
to future work. Our cost analysis assumes uniform token pricing and may
underestimate latency-bounded deployments. Human evaluators were drawn
from the authors' organisation and may have shared priors.

## 5. Conclusion

Typed agent hand-offs improve reliability over both single-agent CoT and
free-chat multi-agent baselines. We release the AW-7 schemas under MIT.
