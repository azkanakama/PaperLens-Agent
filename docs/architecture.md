# Architecture

```
                    ┌────────────────────────────┐
                    │       orchestrator         │
                    └──────────────┬─────────────┘
                                   │
                          ┌────────▼────────┐
                          │   paper scout   │  → records[]
                          └────────┬────────┘
                                   │
        ┌──────────────┬───────────┼───────────────┬──────────────┐
        ▼              ▼           ▼               ▼              ▼
   abstract     method        result        limitation       (parallel
   reader       extractor     analyzer       finder           reads)
        │              │           │               │
        └──────────────┴────┬──────┴───────────────┘
                            │
                  ┌─────────▼──────────┐
                  │ claim comparator   │
                  └─────────┬──────────┘
                            │
                  ┌─────────▼──────────┐
                  │ literature review  │  →  brief
                  └────────────────────┘
```

## Document hand-offs

- `PaperRecord` — id, title, year, venue, file, tags, char count.
- `AbstractReading` — digest + contribution claims + confidence 0-1.
- `MethodCard` — setup / baselines / benchmarks + confidence.
- `ResultCard` — list of `HeadlineNumber` + confidence.
- `ClaimRelation` — pair, relation type, confidence, note.
- `Limitation` — paper id, category, severity, note.
- `LiteratureBrief` — title + markdown body.

Each agent emits a typed dataclass so the literature-review agent can
walk the corpus deterministically without re-reading paper bodies.

## Concurrency

Stages 2-5 (abstract / method / result / limitation) are independent and
will run in parallel in v0.2. The reference implementation runs them
sequentially for clarity.
