from __future__ import annotations

from ai.features import build_feature_dict
from core.prediction.model import load_model_bundle
from core.prediction.confidence import confidence_from_probabilities
from core.prediction.anomaly import calculate_anomaly_score, anomaly_level


def predict_from_payload(payload: dict) -> dict:
    bundle = load_model_bundle()
    if bundle is None:
        raise FileNotFoundError("AI model not found. Train model first with ai/train.py")

    model = bundle["model"]
    feature_names = bundle["feature_names"]

    feature_dict = build_feature_dict(payload)
    feature_vector = [feature_dict[name] for name in feature_names]

    prediction_label = str(model.predict([feature_vector])[0])

    probability_map = {}
    confidence_score = 0.0

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba([feature_vector])[0]
        probability_map = {
            cls: round(float(prob), 4)
            for cls, prob in zip(model.classes_, probabilities)
        }
        confidence_score = confidence_from_probabilities(probabilities)

    anomaly_score = calculate_anomaly_score(feature_dict)
    anomaly_status = anomaly_level(anomaly_score)

    return {
        "prediction_label": prediction_label,
        "confidence_score": confidence_score,
        "anomaly_score": anomaly_score,
        "anomaly_status": anomaly_status,
        "probabilities": probability_map,
        "feature_values": feature_dict,
    }
