from __future__ import annotations


def compare_numeric_records(record_a: dict, record_b: dict, keys: list[str]) -> list[dict]:
    results = []

    for key in keys:
        a = record_a.get(key, 0)
        b = record_b.get(key, 0)

        try:
            a_val = float(a)
            b_val = float(b)
            delta = round(b_val - a_val, 4)
        except (TypeError, ValueError):
            a_val = a
            b_val = b
            delta = "N/A"

        results.append(
            {
                "metric": key,
                "record_a": a_val,
                "record_b": b_val,
                "delta": delta,
            }
        )

    return results
