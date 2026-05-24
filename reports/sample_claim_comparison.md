# Sample Claim Comparison

> Cross-paper claim relations as adjudicated by the claim-comparator
> agent. Confidence is reported per relation.

## ⚔ [P1] vs [P3] — conflict (confidence 0.74)

[P1] argues that 1M context plus typed hand-offs make multi-agent
pipelines reliable on long-horizon tasks. [P3] shows that 1M-context
advantage collapses on distractor-heavy and instruction-drift regimes.

The conflict is not direct but operational: [P1] relies on the assumption
that the orchestrator can place the entire repository in one model call;
[P3] shows that placement alone is not enough when context contains
adversarial filler.

## ↔ [P2] vs [P3] — support (confidence 0.69)

[P2] claims retrieval matters more than parameter scale. [P3] argues
that long context only helps when the corpus is well-curated. Both
positions converge on disciplined context management as the load-bearing
intervention.

## ⊥ [P1] vs [P2] — orthogonal (confidence 0.81)

[P1] and [P2] tackle different problem domains (agentic SE vs
multimodal VQA) but both succeed by imposing structure on context.
Their claims do not directly overlap but neither contradicts the other.

## Net assessment

If the literature were to settle today, the strongest position would be:
**1M context is a tool, not a guarantee.** [P3]'s regime decomposition
gives the field a falsifiable measurement; [P1] and [P2] can be re-run
under [P3]'s regime D to validate their own claims.
