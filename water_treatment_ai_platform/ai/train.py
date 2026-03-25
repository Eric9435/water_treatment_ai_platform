from __future__ import annotations

from pathlib import Path
import pandas as pd

from core.prediction.training import train_classifier_from_dataframe


def main() -> None:
    data_path = Path("data/sample/training_dataset.csv")
    if not data_path.exists():
        raise FileNotFoundError(f"Training dataset not found: {data_path}")

    df = pd.read_csv(data_path)
    result = train_classifier_from_dataframe(df, label_column="risk_label")

    print("Model trained successfully.")
    print(f"Model path: {result.model_path}")
    print(f"Train rows: {result.train_rows}")
    print(f"Test rows : {result.test_rows}")
    print(f"Accuracy  : {result.accuracy}")


if __name__ == "__main__":
    main()
