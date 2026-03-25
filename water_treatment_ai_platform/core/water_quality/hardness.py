from core.shared.thresholds import HARDNESS_MAX

def check_hardness(value: float):
    if value > HARDNESS_MAX:
        return "WARNING", 5
    return "NORMAL", 0
