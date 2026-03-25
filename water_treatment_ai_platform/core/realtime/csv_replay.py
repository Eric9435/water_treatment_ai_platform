import pandas as pd
import time

from core.realtime.data_buffer import global_buffer


def replay_csv(file_path: str, interval_sec: float = 1.0):
    print(f"📂 Loading CSV: {file_path}")

    df = pd.read_csv(file_path)

    print(f"✅ Loaded {len(df)} rows")
    print("🚀 Realtime loop started...")

    while True:
        for i, row in df.iterrows():
            record = row.to_dict()
            print(f"➡️ Sending row {i}: {record}")

            global_buffer.add(record)

            time.sleep(interval_sec)
