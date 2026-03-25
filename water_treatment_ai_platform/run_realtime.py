import time
import pandas as pd
from pathlib import Path

SOURCE = Path("data/sample/realtime_sample.csv")
TARGET = Path("data/uploads/realtime_live.csv")

print("🚀 Starting realtime replay...")

df = pd.read_csv(SOURCE)
TARGET.parent.mkdir(parents=True, exist_ok=True)

print(f"✅ Loaded {len(df)} rows")

while True:
    # optional: start fresh each cycle
    if TARGET.exists():
        TARGET.unlink()

    for i, row in df.iterrows():
        row_df = pd.DataFrame([row.to_dict()])

        if TARGET.exists():
            row_df.to_csv(TARGET, mode="a", header=False, index=False)
        else:
            row_df.to_csv(TARGET, index=False)

        print(f"➡️ Wrote row {i}: {row.to_dict()}")
        time.sleep(1)
