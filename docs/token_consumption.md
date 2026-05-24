# Token consumption model

## Per-run envelope

| Agent              | Tier            | Tokens / run |
| ------------------ | --------------- | ------------ |
| paper_scout        | mimo-v2.5       | ~9k          |
| abstract_reader    | mimo-v2.5       | ~2k          |
| method_extractor   | mimo-v2.5       | ~2k          |
| result_analyzer    | mimo-v2.5-pro   | ~9k          |
| claim_comparator   | mimo-v2.5-pro   | ~10k         |
| limitation_finder  | mimo-v2.5       | ~2k          |
| literature_review  | mimo-v2.5-pro   | ~30k         |
| **Total**          |                 | **~65k**     |

## Lab-scale projection

- 500 runs / day at active research lab cadence
  (postdocs + grad students + nightly arXiv watch).
- ~36 M tokens / day
- ~1.08 B tokens / month per lab
- 4 B+ tokens / month at multi-lab institute scale.

## Why the ratio matters

The literature-review agent dominates because it conditions on the
entire analysed corpus. This is exactly the workload MiMo's 1 M context
is designed for: every prior agent's typed dataclass plus the full
paper bodies fit in a single call.
