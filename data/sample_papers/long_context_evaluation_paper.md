# Long-Context Evaluation: When 1M Tokens Helps and When It Hurts

**Authors:** Ferreira, B.; N'Guessan, K.; Pham, L.
**Venue:** Long-Context Workshop, 2026.

## Abstract

We design four evaluation regimes for long-context language models that
isolate three failure modes: (1) attention dilution on irrelevant
context, (2) position-induced forgetting, and (3) instruction drift on
long instructions. We find that 1M-context models match short-context
peers on the first regime but degrade by 8-14 points on regimes 2 and 3.

## 1. Introduction

Long-context evaluations focus on needle-in-a-haystack retrieval, which
saturates quickly. We propose four regimes that stress different failure
modes and report results on six recent long-context models.

## 2. Method

Regime A: clean retrieval (one needle, otherwise relevant context).
Regime B: distractor retrieval (one needle, 90% adversarial filler).
Regime C: position-induced forgetting (key fact at 5%, 50%, 95% of context).
Regime D: instruction drift (multi-turn with shifting instructions).

## 3. Results

We report exact-match accuracy on each regime. Results from six recent
1M-context models, normalised so that 1.0 is parity with the strongest
short-context baseline.

| Regime          | Best 1M model | Median 1M | Short-context strong |
| --------------- | ------------- | --------- | --------------------- |
| A (clean)       | 1.04          | 0.97      | 1.00                  |
| B (distractors) | 0.92          | 0.84      | 1.00                  |
| C (position)    | 0.88          | 0.79      | 1.00                  |
| D (drift)       | 0.86          | 0.74      | 1.00                  |

Long context helps on regime A and is neutral-to-harmful on the others
once attention has to reject irrelevant content.

## 4. Limitations

Our evaluation is in English only. We do not test multimodal long
context. The strong short-context baseline is a hand-tuned 8B model and
may not represent typical short-context deployments.

## 5. Conclusion

The claim that 1M context "solves" long-document workflows
(see Park et al., 2025) is too strong. 1M context is a powerful tool when
the corpus is well-curated, and a liability when it is not.
