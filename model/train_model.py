import numpy as np
import pandas as pd
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "heart_disease.csv")
MODEL_OUT   = os.path.join(BASE_DIR, "heart_model.pkl")
SCALER_OUT  = os.path.join(BASE_DIR, "scaler.pkl")
ENCODER_OUT = os.path.join(BASE_DIR, "label_encoder.pkl")

FEATURES = ["age","gender","chest_pain_type","resting_bp","cholesterol",
            "fasting_blood_sugar","max_heart_rate","exercise_angina","oldpeak"]

print("Loading dataset...")
df = pd.read_csv(DATA_PATH)
X = df[FEATURES].values
y = df["risk_level"].values

le = LabelEncoder()
le.fit(["Low","Moderate","High","Critical"])
y_enc = le.transform(y)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y_enc, test_size=0.2, random_state=42, stratify=y_enc)

print("Training MLP model...")
model = MLPClassifier(
    hidden_layer_sizes=(128, 64, 32, 16),
    activation="relu",
    solver="adam",
    max_iter=300,
    random_state=42,
    early_stopping=True,
    validation_fraction=0.15,
    verbose=True
)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\n✅ Test Accuracy: {acc*100:.2f}%")
print(classification_report(y_test, y_pred, target_names=le.classes_))

with open(MODEL_OUT,   "wb") as f: pickle.dump(model, f)
with open(SCALER_OUT,  "wb") as f: pickle.dump(scaler, f)
with open(ENCODER_OUT, "wb") as f: pickle.dump(le, f)

print(f"✅ Saved: {MODEL_OUT}")
print(f"✅ Saved: {SCALER_OUT}")
print(f"✅ Saved: {ENCODER_OUT}")
