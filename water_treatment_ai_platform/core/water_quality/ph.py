from core.shared.thresholds import PH_MIN, PH_MAX

def check_ph(value: float) -> tuple[str, float]:
    if value < PH_MIN or value > PH_MAX:
        return "CRITICAL", 20
    return "NORMAL", 0


