# 01 · Chunk boundaries are a retrieval decision

[Course index](../README.md#curriculum) · [Next](./02-rank-documents.md)

**Prerequisites:** Python collections and functions; no model, GPU, API key or paid account.

**Outcome:** Implement `chunk_words(text, size, overlap=0)` and explain its assumptions.

Retrieval returns chunks, so chunk boundaries decide what evidence can be retrieved together. A long document may contain the answer but still be hard to retrieve when an important definition and its qualification fall in separate chunks. Overlap repeats boundary material to make that failure less likely, at the cost of more storage and repeated context.

This lab splits on whitespace and groups at most `size` words per chunk. For chunk size three and overlap one, `one two three four five` becomes `one two three` followed by `three four five`. The next start is the previous end minus the overlap. Require `0 <= overlap < size`; otherwise the algorithm may fail to make progress.

Stop after the first chunk reaches the document end. Continuing with an overlapped start after that point can create unnecessary suffix-only chunks. Empty text yields no chunks. Whitespace is normalized by joining words with a single space, so this helper does not preserve exact character offsets.

**Exercise.** Implement the boundary rule and test both a short final chunk and a document whose last full chunk already reaches the end. Explain how you would preserve document ID, offsets and revision when turning this into an ingestion component.

Words are not model tokens. Different languages, code, punctuation and tokenizers make word counts a poor context-window guarantee. Use a provider/model-specific tokenizer in a real budget calculation, and measure retrieval quality with labeled queries rather than selecting chunk size by aesthetic preference.

**Extension.** Compare overlapping fixed windows with paragraph boundaries on three synthetic documents. Include a query whose answer crosses a boundary. Record recall at a fixed retrieval budget, duplicate context and answer completeness. Keep document revisions and query labels constant across the comparison.

## Worked example

```python
from reference import chunk_words

result = chunk_words('one two three four five', 3, 1)
print(result)
# Expected (numeric values may be represented as floats):
# ['one two three', 'three four five']
```

## Build and check

Edit [`exercises/01_chunk_words.py`](../exercises/01_chunk_words.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 01
python3 check.py --solutions
```

The [public cases](../cases/01_chunk_words.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.python.org/3/library/stdtypes.html#str.split)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
