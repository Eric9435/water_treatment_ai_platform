def calculate_rejection(feed_tds: float, perm_tds: float) -> float:
    if feed_tds == 0:
        return 0
    return (1 - perm_tds / feed_tds) * 100
