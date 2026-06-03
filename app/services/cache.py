from __future__ import annotations

from collections import deque
from math import sqrt

from app.schemas import CacheEntry


def normalize_text(text: str) -> str:
    return " ".join(text.strip().lower().split())


def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    dot = sum(a * b for a, b in zip(vec_a, vec_b, strict=False))
    norm_a = sqrt(sum(a * a for a in vec_a))
    norm_b = sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


class SemanticCache:
    """Small in-memory response cache for the MVP."""

    def __init__(self, similarity_threshold: float = 0.92, max_entries: int = 200) -> None:
        self.similarity_threshold = similarity_threshold
        self.max_entries = max_entries
        self._entries: deque[CacheEntry] = deque(maxlen=max_entries)

    def lookup(self, prompt: str, embedding: list[float] | None = None) -> CacheEntry | None:
        normalized_prompt = normalize_text(prompt)

        for entry in reversed(self._entries):
            if normalize_text(entry.prompt) == normalized_prompt:
                return entry

        if embedding is None:
            return None

        best_match: CacheEntry | None = None
        best_score = 0.0

        for entry in self._entries:
            if entry.embedding is None:
                continue
            score = cosine_similarity(embedding, entry.embedding)
            if score > best_score:
                best_score = score
                best_match = entry

        if best_match and best_score >= self.similarity_threshold:
            return best_match

        return None

    def store(self, prompt: str, response: str, embedding: list[float] | None = None) -> CacheEntry:
        entry = CacheEntry(prompt=prompt, response=response, embedding=embedding)
        self._entries.append(entry)
        return entry
