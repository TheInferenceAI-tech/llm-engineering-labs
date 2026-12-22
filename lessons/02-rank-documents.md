# 02 · Start with an inspectable retrieval baseline

[Previous](./01-chunk-words.md) · [Course index](../README.md#curriculum) · [Next](./03-reciprocal-rank-fusion.md)

**Prerequisites:** Python collections and functions; no model, GPU, API key or paid account.

**Outcome:** Implement `rank_documents(query, documents, k=3)` and explain its assumptions.

Before connecting a vector database, build a baseline that you can explain for each result. This exercise ranks documents by the fraction of unique query terms present in the document. It lowercases using Unicode case folding, extracts word sequences, and treats repeated terms as one term.

For query `red fox`, a document containing both terms scores one. A document containing `red dog` scores one half. Documents with no matching query term are omitted. Results sort by descending score and then by stable document ID; a fixed tie rule keeps repeated evaluations reproducible.

This score is deliberately simple. It ignores document length, term rarity, word order, morphology, semantic similarity and negation. A document saying `not a red fox` can match perfectly. Calling the helper a search engine or an embedding model would overstate what it does. Its value is an inexpensive reference point and a transparent debugging trace.

**Exercise.** Implement query-term coverage with unique document IDs, a positive result limit and a nonempty tokenized query. Test no matches, repeated query words, ties and duplicate IDs. Do not silently overwrite duplicate document revisions in a lookup table.

Evaluate retrieval independently of generated answers. Create small labeled queries with relevant document IDs and compute recall at a chosen `k`. If the correct evidence was never retrieved, changing a generation prompt cannot make the retrieval step correct. If evidence is retrieved but ignored, that is another failure category.

**Extension.** Add a length-aware lexical ranker or use a maintained BM25 implementation, then compare against this baseline using the same corpus and labels. Keep the candidate IDs and their scores so a changed result can be investigated. Apply tenant and access-control filtering before returning restricted documents.

## Worked example

```python
from reference import rank_documents

result = rank_documents('red fox', [{'id': 'b', 'text': 'red dog'}, {'id': 'a', 'text': 'red fox'}], 2)
print(result)
# Expected (numeric values may be represented as floats):
# [{'id': 'a', 'score': 1}, {'id': 'b', 'score': 0.5}]
```

## Build and check

Edit [`exercises/02_rank_documents.py`](../exercises/02_rank_documents.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 02
python3 check.py --solutions
```

The [public cases](../cases/02_rank_documents.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://nlp.stanford.edu/IR-book/html/htmledition/irbook.html)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
