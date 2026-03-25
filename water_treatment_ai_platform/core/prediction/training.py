from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from ai.features import FEATURE_COLUMNS
from core.prediction.model import save_model_bundle


@dataclass
class TrainingResult:
    model_path: str
    train_rows: int
    test_rows: int
    accuracy: float


def prepare_training_dataframe(df: pd.DataFrame, label_column: str = "risk_label") -> pd.DataFrame:
    clean_df = df.copy()

    for col in FEATURE_COLUMNS:
        if col not in clean_df.columns:
            clean_df[col] = 0.0

    clean_df = clean_df[FEATURE_COLUMNS + [label_column]].copy()

    for col in FEATURE_COLUMNS:
        clean_df[col] = pd.to_numeric(clean_df[col], errors="coerce").fillna(0.0)

    clean_df[label_column] = clean_df[label_column].astype(str)
    return clean_df


def train_classifier_from_dataframe(df: pd.DataFrame, label_column: str = "risk_label") -> TrainingResult:
    df = prepare_training_dataframe(df, label_column)

    if len(df) < 10:
        raise ValueError("Training dataset must contain at least 10 rows.")

    X = df[FEATURE_COLUMNS]
    y = df[label_column]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y if y.nunique() > 1 else None,
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        min_samples_split=4,
        min_samples_leaf=2,
        random_state=42,
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    bundle = {
        "model": model,
        "feature_names": FEATURE_COLUMNS,
        "label_column": label_column,
        "classes": list(model.classes_),
        "accuracy": round(float(accuracy), 4),
    }

    model_path = save_model_bundle(bundle)

    return TrainingResult(
        model_path=model_path,
        train_rows=len(X_train),
        test_rows=len(X_test),
        accuracy=round(float(accuracy), 4),
    )
