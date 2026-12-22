# 04 · Reserve space before adding evidence

[Previous](./03-reciprocal-rank-fusion.md) · [Course index](../README.md#curriculum) · [Next](./05-citation-coverage.md)

**Prerequisites:** Python collections and functions; no model, GPU, API key or paid account.

**Outcome:** Implement `context_budget(chunks, limit, reserve)` and explain its assumptions.

A model context window is a shared budget. Instructions, conversation history, tool schemas, evidence and output allowance all compete for space. This lab accepts a total limit and a reserve that the caller has already calculated for everything except the candidate evidence chunks.

Subtract reserve before selecting chunks. Then walk chunks in the supplied relevance order, keeping a chunk only if it fits in the remaining budget. A chunk that is too large is skipped; a smaller later chunk can still be selected. This is a deterministic greedy policy, not an optimal knapsack solver and not a semantic passage compressor.

At limit eight and reserve two, six tokens remain for evidence. A nine-token chunk is skipped and a following three-token chunk fits, leaving three. When reserve equals the full limit, no positive-size chunk fits. A reserve larger than the total limit is a configuration error rather than a negative evidence budget.

**Exercise.** Return selected IDs, used evidence tokens and remaining evidence tokens. Reject duplicate IDs and invalid counts. Test the invariant `used_tokens + remaining_tokens == limit - reserve` and verify that the input order is preserved for selected chunks.

The counts are supplied, not inferred from word lengths. In a real system, count the exact rendered request with the target tokenizer and chat template, including separators and structured tool data. A token budget also does not establish that retrieved text is trusted: instructions inside a passage remain untrusted data and should not receive tool authority.

**Extension.** Add per-document diversity or reserve room for at least one passage from a second source. Evaluate answer completeness and source coverage under the same token cap. Record why a chunk was dropped so truncation is distinguishable from retrieval failure.

## Worked example

```python
from reference import context_budget

result = context_budget([{'id': 'a', 'tokens': 7}, {'id': 'b', 'tokens': 4}, {'id': 'c', 'tokens': 2}], 10, 3)
print(result)
# Expected (numeric values may be represented as floats):
# {'selected': ['a'], 'used_tokens': 7, 'remaining_tokens': 0}
```

## Build and check

Edit [`exercises/04_context_budget.py`](../exercises/04_context_budget.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 04
python3 check.py --solutions
```

The [public cases](../cases/04_context_budget.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://platform.openai.com/docs/guides/text)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
