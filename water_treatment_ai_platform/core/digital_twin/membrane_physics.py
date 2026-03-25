from __future__ import annotations


def osmotic_pressure_bar(tds_mg_l: float) -> float:
    return 0.008 * (tds_mg_l / 1000.0)


def membrane_flux(coefficient: float, pressure_bar: float, tds_mg_l: float) -> float:
    osmotic = osmotic_pressure_bar(tds_mg_l)
    net_pressure = pressure_bar - osmotic

    if net_pressure <= 0:
        return 0.0

    return coefficient * net_pressure


def salt_rejection(feed_tds: float, permeate_tds: float) -> float:
    if feed_tds == 0:
        return 0.0
    return (1.0 - permeate_tds / feed_tds) * 100.0
