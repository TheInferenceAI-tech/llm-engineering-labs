# 05 · Citations need identity checks and meaning checks

[Previous](./04-context-budget.md) · [Course index](../README.md#curriculum)

**Prerequisites:** Python collections and functions; no model, GPU, API key or paid account.

**Outcome:** Implement `citation_coverage(claims, valid_source_ids)` and explain its assumptions.

A citation can point to a real document and still fail to support the sentence beside it. Separate three questions: does the identifier exist, is the referenced revision the one retrieved, and does that passage support the claim? This exercise addresses only the first question.

Represent an answer as claims with nonempty text and a list of cited source IDs. A claim counts toward identifier coverage when it cites at least one source and all of its IDs are present in the allowed source set. Unknown IDs are reported separately. An empty answer is rejected rather than being awarded a perfect coverage score.

For two claims where only the first cites known source `s1`, coverage is one half. A claim citing both `s1` and unknown `bad` does not count as covered under this strict policy. Repeating `s1` does not create additional coverage. The word `cited` in the output is intentional: this code does not perform entailment checking or factual verification.

**Exercise.** Calculate the identifier coverage, claim count and sorted unknown IDs. Test duplicate citations, uncited claims, a mixed known/unknown claim and an empty answer. Explain why one hundred percent identifier coverage must not be presented as one hundred percent answer accuracy.

A useful evaluation also needs abstention cases, contradictory passages, outdated versions, unanswerable questions and claims requiring multiple sources. Human or separately validated semantic review must inspect whether a passage supports the actual claim. A model-generated citation label is not an authorization to expose a private source to the current reader.

**Extension.** Add quoted evidence spans and validate that they exist within the exact retrieved revision. Then create a counterexample where the quote exists but is used out of context. Keep structural checks, retrieval relevance and semantic support as separate report fields.

## Worked example

```python
from reference import citation_coverage

result = citation_coverage([{'text': 'First claim', 'sources': ['s1']}, {'text': 'Second claim', 'sources': []}], ['s1'])
print(result)
# Expected (numeric values may be represented as floats):
# {'claims': 2, 'cited_claims': 1, 'coverage': 0.5, 'unknown_sources': []}
```

## Build and check

Edit [`exercises/05_citation_coverage.py`](../exercises/05_citation_coverage.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 05
python3 check.py --solutions
```

The [public cases](../cases/05_citation_coverage.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://www.w3.org/TR/annotation-model/)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
