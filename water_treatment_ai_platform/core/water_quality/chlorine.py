from core.shared.thresholds import CHLORINE_MIN, CHLORINE_MAX

def check_chlorine(value: float):
    if value < CHLORINE_MIN or value > CHLORINE_MAX:
        return "CRITICAL", 15
    return "NORMAL", 0
