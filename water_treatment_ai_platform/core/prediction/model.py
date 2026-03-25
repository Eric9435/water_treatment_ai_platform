from __future__ import annotations

from pathlib import Path
import joblib

from config import AI_MODEL_PATH


def save_model_bundle(bundle: dict) -> str:
    model_path = Path(AI_MODEL_PATH)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(bundle, model_path)
    return str(model_path)


def load_model_bundle() -> dict | None:
    model_path = Path(AI_MODEL_PATH)
    if not model_path.exists():
        return None
    return joblib.load(model_path)
