# Safety

## Public demo

- No API key required, no outbound network calls.
- Sample papers are entirely synthetic. They are written to expose
  realistic structural shapes (abstract / method / results /
  limitations) without representing any real publication.
- `.env.example` contains placeholders; `.env` is gitignored.

## Production

- Live mode requires `PUBLIC_DEMO_MODE=false` and a real `MIMO_API_KEY`.
- The pipeline never executes any code from the corpus. It treats every
  paper file as text input only.
- All file reads are confined to the configured corpus directory.

## What this product does NOT do

- It does not download papers from external sources.
- It does not modify the corpus.
- It does not claim correctness — every reading is confidence-scored,
  every claim is cited, and every limitation is surfaced explicitly.

## Reviewer artefact policy

Reports under `reports/` are generated artefacts. They contain stable
paper IDs and quoted methodology. Each reading is paired with a
confidence score so a human reviewer can decide what to trust.
