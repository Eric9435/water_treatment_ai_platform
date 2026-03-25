from core.shared.thresholds import MAX_SPECIFIC_ENERGY

def energy_status(se):
    if se > MAX_SPECIFIC_ENERGY:
        return "CRITICAL"
    elif se > 1.2:
        return "WARNING"
    return "NORMAL"
