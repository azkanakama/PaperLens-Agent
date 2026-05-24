# Roadmap

## v0.2 — corpus scale

- Parallel execution of stages 2-5 (abstract / method / result /
  limitation).
- Optional arXiv adapter to ingest papers by ID.
- Caching layer keyed on paper hash to avoid re-reading unchanged inputs.

## v0.3 — review depth

- Citation-graph integration: when a paper cites another in the corpus,
  surface the citation context and reconcile it with the claim graph.
- Quantitative claim extraction: pull out numeric claims with
  uncertainty so the comparator can tell "0.92 ± 0.02" apart from
  "around 92%".

## v0.4 — multilingual

- Native-language abstract reading for non-English papers, with an
  English bridge in the literature-review brief.

## v0.5 — review surface

- Optional Notion / Obsidian export so the brief lands inside the
  reviewer's existing knowledge graph.
- Diff-mode: compare two passes over the same corpus and highlight
  what changed in the literature-review brief.
