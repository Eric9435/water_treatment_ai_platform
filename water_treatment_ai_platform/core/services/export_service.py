from __future__ import annotations

import pandas as pd


def records_to_dataframe(records: list[dict]) -> pd.DataFrame:
    return pd.DataFrame(records)


def records_to_csv_bytes(records: list[dict]) -> bytes:
    df = records_to_dataframe(records)
    return df.to_csv(index=False).encode("utf-8")
