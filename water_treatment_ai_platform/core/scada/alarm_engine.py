def check_alarms(record: dict) -> list[str]:
    alarms = []

    if record.get("pressure", 0) > 12:
        alarms.append("High pressure")

    if record.get("tds", 0) > 800:
        alarms.append("High TDS")

    if record.get("flow", 0) < 10:
        alarms.append("Low flow")

    return alarms
