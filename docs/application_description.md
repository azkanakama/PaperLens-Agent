# Application description

**PaperLens Agent** is a terminal-first multi-agent research-paper
analysis system. It ingests a curated corpus of papers, summarises each,
extracts methodology, normalises results, compares claims across papers,
finds limitations, and synthesises a literature-review brief.

The product is built for researchers, postdocs, and graduate students
who want to read a corpus the way a careful reviewer would — with stable
paper IDs, confidence-scored readings, and explicit cross-paper claim
relations.

## Output artefacts

- Per-paper digest with `[P1] [P2] ...` citation markers.
- Method extraction (setup, baselines, benchmarks).
- Headline numbers from results sections.
- Cross-paper claim graph (conflict / support / orthogonal).
- Limitation classification (`scope`, `baseline`, `evaluator-bias`, …).
- Literature-review brief with explicit research gaps.

## Operator workflow

```
python3 main.py
```

The terminal output uses confidence bars and citation markers so a
reviewer can scan the whole corpus in one screen. Reports land under
`reports/`. The pipeline is offline by default.
