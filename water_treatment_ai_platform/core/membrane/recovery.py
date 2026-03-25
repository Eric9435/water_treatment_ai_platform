def calculate_recovery(feed: float, permeate: float) -> float:
    if feed == 0:
        return 0
    return (permeate / feed) * 100
