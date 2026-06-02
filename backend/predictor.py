import numpy as np
import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "..", "model")

_model = _scaler = _encoder = None

def _load():
    global _model, _scaler, _encoder
    if _model is None:
        with open(os.path.join(MODEL_DIR, "heart_model.pkl"),    "rb") as f: _model   = pickle.load(f)
        with open(os.path.join(MODEL_DIR, "scaler.pkl"),         "rb") as f: _scaler  = pickle.load(f)
        with open(os.path.join(MODEL_DIR, "label_encoder.pkl"),  "rb") as f: _encoder = pickle.load(f)

RISK_COLORS = {"Low":"#22c55e","Moderate":"#f59e0b","High":"#f97316","Critical":"#ef4444"}
RISK_TIPS   = {
    "Low":      "Maintain your healthy lifestyle with regular exercise and a balanced diet.",
    "Moderate": "Consider lifestyle changes: reduce sodium intake, exercise regularly, and monitor BP.",
    "High":     "Consult a cardiologist. Medication review and lifestyle intervention are recommended.",
    "Critical": "Seek immediate medical attention. Urgent cardiology evaluation required.",
}

def predict(features: dict) -> dict:
    _load()
    inp = np.array([[features["age"], features["gender"], features["chest_pain_type"],
                     features["resting_bp"], features["cholesterol"], features["fasting_blood_sugar"],
                     features["max_heart_rate"], features["exercise_angina"], features["oldpeak"]]])
    scaled    = _scaler.transform(inp)
    probs     = _model.predict_proba(scaled)[0]
    classes   = _encoder.classes_
    pred_idx  = int(np.argmax(probs))
    predicted = classes[pred_idx]
    confidence = round(float(probs[pred_idx]) * 100, 1)
    breakdown  = {c: round(float(p)*100, 1) for c, p in zip(classes, probs)}

    flags = []
    if features["age"] > 60:              flags.append("Age > 60")
    if features["resting_bp"] > 140:      flags.append("High Resting BP")
    if features["cholesterol"] > 240:     flags.append("High Cholesterol")
    if features["exercise_angina"] == 1:  flags.append("Exercise-induced Angina")
    if features["oldpeak"] > 2:           flags.append("Significant ST Depression")
    if features["fasting_blood_sugar"]==1: flags.append("Elevated Fasting Blood Sugar")

    return {
        "risk_level": predicted, "confidence": confidence,
        "breakdown": breakdown, "color": RISK_COLORS[predicted],
        "tip": RISK_TIPS[predicted], "risk_flags": flags,
        "status": f"{predicted} Risk",
    }
