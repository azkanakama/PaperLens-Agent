# MiMo integration

PaperLens Agent uses both MiMo tiers; the assignment matches the
reasoning depth of each agent.

## Tier mapping

- **mimo-v2.5**
  - paper_scout — bibliographic indexing
  - abstract_reader — abstract summarisation
  - method_extractor — section extraction
  - limitation_finder — limitation classification

- **mimo-v2.5-pro**
  - result_analyzer — numeric normalisation across heterogeneous tables
  - claim_comparator — adjudicating conflict / support / orthogonal
  - literature_review — corpus-level synthesis with [P1][P2] citations

## 1 M context

The literature-review agent reads the entire corpus plus every prior
agent's structured output in one call. Without 1 M context the agent
would have to chunk and reconcile, which loses cross-paper relations.

## Multilingual readiness

The pipeline is corpus-agnostic; the demo corpus is English. MiMo's
multilingual coverage is the rationale for using it here over a
narrowly-scoped English-only model.
