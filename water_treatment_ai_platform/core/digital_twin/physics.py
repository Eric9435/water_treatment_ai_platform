from __future__ import annotations

import math

RHO_WATER = 1000.0
G = 9.81
MU_WATER = 0.001


def velocity(flow_m3_h: float, diameter_m: float) -> float:
    if diameter_m <= 0:
        return 0.0
    flow_m3_s = flow_m3_h / 3600.0
    area = math.pi * (diameter_m ** 2) / 4.0
    if area == 0:
        return 0.0
    return flow_m3_s / area


def reynolds_number(v: float, d: float, mu: float = MU_WATER) -> float:
    if mu == 0 or d <= 0:
        return 0.0
    return (RHO_WATER * v * d) / mu


def friction_factor(re_number: float) -> float:
    if re_number <= 0:
        return 0.0
    if re_number < 2000:
        return 64.0 / re_number
    return 0.316 / (re_number ** 0.25)
