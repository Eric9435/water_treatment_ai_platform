def calculate_quality_index(scores: list[float]) -> float:
    if not scores:
        return 100
    return max(0, 100 - sum(scores))
