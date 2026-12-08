"""Categorize short feedback samples using transparent keyword sets."""

from collections import Counter
from re import findall

POSITIVE = frozenset({"good", "great", "helpful", "easy", "love"})
NEGATIVE = frozenset({"bad", "slow", "broken", "hard", "hate"})


def categorize(text: str) -> str:
    """Return positive, negative, or mixed/neutral based on explicit words."""
    tokens = set(findall(r"[a-z0-9']+", text.lower()))
    positive = bool(tokens & POSITIVE)
    negative = bool(tokens & NEGATIVE)
    if positive and not negative:
        return "positive"
    if negative and not positive:
        return "negative"
    return "mixed_or_neutral"


def summarize(feedback: list[str]) -> dict[str, int]:
    """Count categories while preserving a stable set of output keys."""
    counts = Counter(categorize(text) for text in feedback)
    return {
        "positive": counts["positive"],
        "negative": counts["negative"],
        "mixed_or_neutral": counts["mixed_or_neutral"],
    }
