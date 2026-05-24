# Proof materials

## What to inspect

1. **Terminal output** — `python3 main.py` prints confidence bars,
   citation markers, and the cross-paper claim relations on a single
   screen.
2. **Reports** — `reports/sample_*.md` are canonical output examples;
   `reports/generated_brief.md` is rewritten on every run.
3. **Sample corpus** — three synthetic papers under
   `data/sample_papers/` with realistic abstract / method / results
   shape.
4. **Token model** — `docs/token_consumption.md` documents the
   ~65k-per-run envelope and the lab-scale projection.

## How to validate

```
python3 main.py
bash scripts/secret_scan.sh
bash scripts/create-proof-zip.sh
```

The secret scan must report `Secret scan passed: no real credentials
found.` and the zip script must produce
`paperlens-agent-proof.zip`.

## Suggested screenshots

- `python3 main.py` — confidence bars + cross-paper claim glyphs
- `reports/sample_literature_review_brief.md` rendered with [P1][P2] citations
- `reports/sample_research_gap_report.md` for the explicit gap analysis
