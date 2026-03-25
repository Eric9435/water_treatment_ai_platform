from core.shared.thresholds import MAX_DP

def fouling_index(dp: float):
    if dp > MAX_DP:
        return 80, "CRITICAL"
    elif dp > 1.5:
        return 50, "WARNING"
    return 10, "NORMAL"
