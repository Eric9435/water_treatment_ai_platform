from __future__ import annotations


def confidence_from_probabilities(probabilities) -> float:
    probs = list(probabilities)
    if not probs:
        return 0.0
    return round(max(probs) * 100.0, 2)
