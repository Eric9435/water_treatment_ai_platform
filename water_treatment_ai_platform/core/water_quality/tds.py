from core.shared.thresholds import TDS_MAX

def check_tds(value: float):
    if value > TDS_MAX:
        return "WARNING", 10
    return "NORMAL", 0
