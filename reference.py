"""Original InferenceAI educational reference; see lesson limits before reuse."""
from __future__ import annotations

import math


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Expected a finite number")
    if not math.isfinite(value):
        raise ValueError("Expected a finite number")
    return float(value)


def _integer(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"Expected an integer >= {minimum}")
    return value


def _numbers(values, nonempty=True):
    result = [_number(value) for value in values]
    if nonempty and not result:
        raise ValueError("Expected a nonempty sequence")
    return result

import re


def _identifier(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("IDs must be nonempty strings")
    return value


def chunk_words(text, size, overlap=0):
    """Whitespace chunks; word counts here are not model tokenizer counts."""
    _integer(size, 1)
    _integer(overlap)
    if overlap >= size:
        raise ValueError("Overlap must be smaller than chunk size")
    if not isinstance(text, str):
        raise ValueError("Text must be a string")
    words, result, start = text.split(), [], 0
    while start < len(words):
        end = min(start + size, len(words))
        result.append(" ".join(words[start:end]))
        if end == len(words):
            break
        start = end - overlap
    return result


def rank_documents(query, documents, k=3):
    """Query-term coverage baseline with deterministic ID ordering on ties."""
    _integer(k, 1)
    if not isinstance(query, str):
        raise ValueError("Query must be text")
    terms = set(re.findall(r"\w+", query.casefold()))
    if not terms:
        raise ValueError("Query must contain a word")
    seen, ranked = set(), []
    for document in documents:
        identifier = _identifier(document.get("id"))
        if identifier in seen or not isinstance(document.get("text"), str):
            raise ValueError("Need unique IDs and text documents")
        seen.add(identifier)
        words = set(re.findall(r"\w+", document["text"].casefold()))
        score = len(terms & words) / len(terms)
        if score:
            ranked.append({"id": identifier, "score": score})
    return sorted(ranked, key=lambda row: (-row["score"], row["id"]))[:k]


def reciprocal_rank_fusion(rankings, constant=60):
    """Sum 1/(constant+one-based rank); duplicate IDs count once per ranking."""
    _integer(constant)
    scores = {}
    for ranking in rankings:
        seen = set()
        for rank, identifier in enumerate(ranking, start=1):
            _identifier(identifier)
            if identifier not in seen:
                scores[identifier] = scores.get(identifier, 0.0) + 1 / (constant + rank)
                seen.add(identifier)
    return [{"id": identifier, "score": score} for identifier, score in sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))]


def context_budget(chunks, limit, reserve):
    """Greedy in supplied relevance order, skipping chunks that do not fit."""
    _integer(limit, 1)
    _integer(reserve)
    if reserve > limit:
        raise ValueError("Reserve exceeds the context limit")
    available, selected, seen, used = limit - reserve, [], set(), 0
    for chunk in chunks:
        identifier, count = _identifier(chunk.get("id")), _integer(chunk.get("tokens"), 1)
        if identifier in seen:
            raise ValueError("Chunk IDs must be unique")
        seen.add(identifier)
        if used + count <= available:
            selected.append(identifier)
            used += count
    return {"selected": selected, "used_tokens": used, "remaining_tokens": available - used}


def citation_coverage(claims, valid_source_ids):
    """Check citation identifiers only; this does not establish factual support."""
    if not claims:
        raise ValueError("Need at least one claim")
    valid = {_identifier(value) for value in valid_source_ids}
    supported, unknown = 0, set()
    for claim in claims:
        if not isinstance(claim.get("text"), str) or not claim["text"].strip():
            raise ValueError("Claims need nonempty text")
        sources = claim.get("sources")
        if not isinstance(sources, list):
            raise ValueError("Claim sources must be a list")
        cited = {_identifier(value) for value in sources}
        unknown.update(cited - valid)
        if cited and cited <= valid:
            supported += 1
    return {"claims": len(claims), "cited_claims": supported, "coverage": supported / len(claims), "unknown_sources": sorted(unknown)}
