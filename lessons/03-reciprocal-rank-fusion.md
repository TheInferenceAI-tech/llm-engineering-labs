# 03 · Combine rankings without mixing score scales

[Previous](./02-rank-documents.md) · [Course index](../README.md#curriculum) · [Next](./04-context-budget.md)

**Prerequisites:** Python collections and functions; no model, GPU, API key or paid account.

**Outcome:** Implement `reciprocal_rank_fusion(rankings, constant=60)` and explain its assumptions.

Two retrieval systems may emit incomparable scores. A cosine similarity near `0.8` and a lexical score near `12` do not tell you how to weight the systems. Reciprocal rank fusion combines ranked identities instead: each appearance contributes `1/(constant + one_based_rank)`.

With rankings `[a,b]` and `[b,c]` and constant sixty, `b` receives `1/62 + 1/61`; `a` receives `1/61`; and `c` receives `1/62`. The combined order is therefore `b,a,c`. The constant dampens the difference between adjacent high ranks; it is a hyperparameter, not a probability calibration mechanism.

This contract counts an ID at most once in each input ranking. A duplicate keeps its original first position. Later positions are not renumbered, so `[a,a,b]` at constant zero assigns one to `a` and one third to `b`. Ideally upstream retrieval already produces unique IDs, but the fusion boundary should still have explicit behavior.

**Exercise.** Aggregate scores by document identity and sort by descending fused score, with ID as the tie-breaker. Reject negative constants and malformed IDs. Verify that a document retrieved by two systems can outrank a document first in only one system.

Fusion does not repair mismatched identities or permissions. A chunk ID from one corpus version cannot safely be combined with a reused ID pointing at another document. Both retrievers must operate within the same authorized corpus and a known revision. A fused ranking is still only a ranking, not proof that its passages answer a question.

**Extension.** Evaluate lexical retrieval, a second synthetic ranking and their fusion against a fixed relevance set. Include a query where fusion makes recall worse. Report both improvements and regressions rather than only the average that supports adoption.

## Worked example

```python
from reference import reciprocal_rank_fusion

result = reciprocal_rank_fusion([['a', 'b'], ['b', 'c']], 60)
print(result)
# Expected (numeric values may be represented as floats):
# [{'id': 'b', 'score': 0.03252247488101534}, {'id': 'a', 'score': 0.01639344262295082}, {'id': 'c', 'score': 0.016129032258064516}]
```

## Build and check

Edit [`exercises/03_reciprocal_rank_fusion.py`](../exercises/03_reciprocal_rank_fusion.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 03
python3 check.py --solutions
```

The [public cases](../cases/03_reciprocal_rank_fusion.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://dl.acm.org/doi/10.1145/1571941.1572114)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
