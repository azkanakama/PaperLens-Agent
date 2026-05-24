# PaperLens Agent

![status](https://img.shields.io/badge/status-public%20demo-blue)
![mode](https://img.shields.io/badge/mode-terminal--first-success)
![python](https://img.shields.io/badge/python-3.10%2B-3776AB)
![mimo](https://img.shields.io/badge/MiMo-v2.5%20%7C%20v2.5%20pro-orange)

> A MiMo-powered terminal-first multi-agent research-paper analysis
> system. Reads a curated corpus, summarises each paper, extracts
> methodology, compares claims with confidence scores, and produces
> literature-review briefs with `[P1] [P2]` citation markers.

---

## Project overview

PaperLens Agent is built for researchers, postdocs, and graduate
students who need a structured second pass over a corpus before
writing a related-work section, a survey, or a research proposal.
Every reading is confidence-scored, every claim is cited by paper ID,
and every cross-paper relation is typed (conflict / support /
orthogonal).

## Core problem

Researchers face long reading queues, papers that hide their
limitations in section 4, and inconsistent terminology across venues.
Comparing claims across a corpus is a chore that does not scale.

PaperLens Agent converts paper collections into structured research
briefs: per-paper digests, methodology cards, headline numbers, claim
relations, limitations, and an explicit list of research gaps that
follow from the analysed corpus.

## Why MiMo

- **mimo-v2.5** for high-frequency reading (paper indexing, abstracts,
  method extraction, limitation classification).
- **mimo-v2.5-pro** for reasoning-heavy synthesis (numeric
  normalisation, claim adjudication, literature-review writing).
- **1 M context** lets the literature-review agent condition on the
  entire corpus + every prior agent's typed output in one call.

## Multi-agent pipeline

```
paper scout
   ├─► abstract reader
   ├─► method extractor          ─► claim comparator ─► literature review
   ├─► result analyzer
   └─► limitation finder
```

| Agent              | Tier            | Output                                  |
| ------------------ | --------------- | --------------------------------------- |
| Paper Scout        | mimo-v2.5       | `PaperRecord[]`                         |
| Abstract Reader    | mimo-v2.5       | digest + claims + confidence            |
| Method Extractor   | mimo-v2.5       | setup + baselines + benchmarks          |
| Result Analyzer    | mimo-v2.5-pro   | headline numbers + confidence           |
| Claim Comparator   | mimo-v2.5-pro   | typed relations (conflict / support / ⊥) |
| Limitation Finder  | mimo-v2.5       | classified limitations                  |
| Literature Review  | mimo-v2.5-pro   | brief + research-gap section            |
| Token Tracker      | local           | per-agent / per-model usage             |

## Terminal demo

```
$ python3 main.py

══════════════════════════════════════════════════════════════
  PaperLens Agent · literature review pipeline
  mode: mock   topic: agentic and long-context AI systems
══════════════════════════════════════════════════════════════

§ 1  paper scout ─────────────────────────────────
     [P1] 2025  Agentic Workflows for Reliable Software Engineering Tasks
     [P2] 2025  Multimodal Reasoning under Resource Constraints
     [P3] 2026  Long-Context Evaluation: When 1M Tokens Helps and When It Hurts

§ 2  abstract reader ─────────────────────────────
     [P1] confidence ████████░░ 0.84
     [P2] confidence ███████░░░ 0.78
     [P3] confidence ████████░░ 0.82
...
§ 5  claim comparator ────────────────────────────
     ⚔ P1 vs P3   conflict     confidence 0.74
     ↔ P2 vs P3   support      confidence 0.69
     ⊥ P1 vs P2   orthogonal   confidence 0.81
```

## Token consumption

- ~65k tokens per run
- 500 runs / day at active-lab cadence
- ~36 M / day · ~1.08 B / month per lab
- 4 B+ / month at multi-lab institute scale

Full breakdown in [`docs/token_consumption.md`](docs/token_consumption.md).

## Sample reports

- [`reports/sample_paper_summary.md`](reports/sample_paper_summary.md)
- [`reports/sample_method_extraction_report.md`](reports/sample_method_extraction_report.md)
- [`reports/sample_claim_comparison.md`](reports/sample_claim_comparison.md)
- [`reports/sample_research_gap_report.md`](reports/sample_research_gap_report.md)
- [`reports/sample_literature_review_brief.md`](reports/sample_literature_review_brief.md)

## Safety

- Offline corpus only; no outbound network calls.
- Synthetic sample papers; no real publications.
- `.env.example` placeholders only; `.env` is gitignored.

Full posture in [`docs/safety.md`](docs/safety.md).

## Quick start

```bash
git clone <repo>
cd PaperLens-Agent
python3 main.py
bash scripts/secret_scan.sh
bash scripts/create-proof-zip.sh
```

Python 3.10+ recommended. No external runtime dependencies for the
public demo.

## Proof materials

See [`docs/proof_materials.md`](docs/proof_materials.md).

## Roadmap

[`docs/roadmap.md`](docs/roadmap.md) — corpus scale, review depth,
multilingual, review surfaces.

## License

[MIT](LICENSE).
