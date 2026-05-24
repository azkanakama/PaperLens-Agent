# Multimodal Reasoning under Resource Constraints

**Authors:** Hayashi, Y.; Okonkwo, E.; Larsson, M.
**Venue:** Workshop on Efficient Multimodal Models, 2025.

## Abstract

We investigate whether small multimodal models can match large baselines
on visual-question-answering tasks when paired with retrieval-augmented
context. On three benchmarks (VQA-RAD, ChartQA, DocVQA-Long), our 7B
multimodal-RAG system reaches 92% of the accuracy of a 70B closed-source
baseline at 11% of the inference cost.

## 1. Introduction

Multimodal models are typically scaled to match closed-source baselines.
We argue that *retrieval* offers a complementary axis: provide the model
with the right two or three images at inference time and the parameter
count matters less.

## 2. Method

We build a 7B vision-language model and pair it with an image-text
retriever trained on 4M image-caption pairs. At inference time, we
retrieve the top-k=3 image passages per query and concatenate them into
the model's visual context.

## 3. Results

| Benchmark   | 70B Baseline | Ours (7B) | Ours (7B + RAG) |
| ----------- | ------------ | --------- | --------------- |
| VQA-RAD     | 0.78         | 0.62      | 0.71            |
| ChartQA     | 0.81         | 0.66      | 0.74            |
| DocVQA-Long | 0.74         | 0.59      | 0.68            |

Our system reaches 92% of the 70B baseline on average at a fraction of
the inference cost.

## 4. Limitations

The retrieval index is built once; we do not study staleness over a year
of incremental updates. The 70B baseline is a closed-source model and we
report numbers from its public leaderboard, not from a controlled
re-evaluation. We do not test on long-tail medical imaging.

## 5. Discussion

Our results contradict the position of Park et al. (2025) that scaling is
the dominant axis: at fixed compute, retrieval pays off more than parameters.
