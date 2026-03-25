from core.shared.thresholds import TURBIDITY_MAX

def check_turbidity(value: float):
    if value > TURBIDITY_MAX:
        return "WARNING", 10
    return "NORMAL", 0


