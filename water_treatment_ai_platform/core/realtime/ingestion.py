from core.realtime.data_buffer import global_buffer


def process_latest():
    data = global_buffer.get_all()

    if not data:
        return None

    latest = data[-1]

    # simple derived metrics
    if "flow" in latest and "pressure" in latest:
        latest["power_est"] = latest["flow"] * latest["pressure"] * 0.1

    return latest
