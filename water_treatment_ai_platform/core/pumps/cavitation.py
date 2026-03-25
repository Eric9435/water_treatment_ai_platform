from core.shared.thresholds import MIN_SUCTION_PRESSURE

def check_cavitation(suction_pressure):
    if suction_pressure < MIN_SUCTION_PRESSURE:
        return "CRITICAL", 20
    return "NORMAL", 0
