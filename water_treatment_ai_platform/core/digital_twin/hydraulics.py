from __future__ import annotations

from core.digital_twin.physics import velocity, reynolds_number, friction_factor, G


def pipe_head_loss(flow_m3_h: float, diameter_m: float, length_m: float) -> float:
    if flow_m3_h <= 0 or diameter_m <= 0 or length_m <= 0:
        return 0.0

    v = velocity(flow_m3_h, diameter_m)
    re = reynolds_number(v, diameter_m)
    f = friction_factor(re)

    if f == 0:
        return 0.0

    hf = f * (length_m / diameter_m) * (v**2 / (2 * G))
    return hf


def pressure_drop_bar(flow_m3_h: float, diameter_m: float, length_m: float) -> float:
    hf = pipe_head_loss(flow_m3_h, diameter_m, length_m)
    return hf * 0.0981
