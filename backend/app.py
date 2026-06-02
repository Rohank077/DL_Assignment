import os
import sys
from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

# Add backend dir to path so imports resolve
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models import db, User, Prediction
from predictor import predict as run_predict

# ── App setup ──────────────────────────────────────────────────────────────────
BASE_DIR     = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + os.path.join(BASE_DIR, "database.db")
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
with app.app_context():
    db.create_all()

# ── Helpers ────────────────────────────────────────────────────────────────────
def err(msg, code=400):
    return jsonify({"error": msg}), code

# ── Frontend routes ────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)

# ── Auth ───────────────────────────────────────────────────────────────────────
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username", "").strip()
    password = data.get("password", "")
    if not username or not password:
        return err("Username and password required")
    if User.query.filter_by(username=username).first():
        return err("Username already taken")
    user = User(username=username, password=generate_password_hash(password))
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "Registered successfully", "user_id": user.id, "username": user.username})

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data.get("username", "")).first()
    if not user or not check_password_hash(user.password, data.get("password", "")):
        return err("Invalid credentials", 401)
    return jsonify({"user_id": user.id, "username": user.username})

# ── Prediction ─────────────────────────────────────────────────────────────────
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    required = [
        "user_id", "age", "gender", "chest_pain_type", "resting_bp",
        "cholesterol", "fasting_blood_sugar", "max_heart_rate",
        "exercise_angina", "oldpeak"
    ]
    for field in required:
        if field not in data:
            return err(f"Missing field: {field}")

    try:
        features = {k: float(data[k]) for k in required if k != "user_id"}
        result   = run_predict(features)
    except Exception as e:
        return err(f"Prediction failed: {str(e)}", 500)

    pred = Prediction(
        user_id             = int(data["user_id"]),
        age                 = int(data["age"]),
        gender              = int(data["gender"]),
        chest_pain_type     = int(data["chest_pain_type"]),
        resting_bp          = int(data["resting_bp"]),
        cholesterol         = int(data["cholesterol"]),
        fasting_blood_sugar = int(data["fasting_blood_sugar"]),
        max_heart_rate      = int(data["max_heart_rate"]),
        exercise_angina     = int(data["exercise_angina"]),
        oldpeak             = float(data["oldpeak"]),
        risk_level          = result["risk_level"],
        confidence          = result["confidence"],
    )
    db.session.add(pred)
    db.session.commit()

    return jsonify({**result, "prediction_id": pred.id})

# ── History ────────────────────────────────────────────────────────────────────
@app.route("/history/<int:user_id>", methods=["GET"])
def history(user_id):
    preds = (
        Prediction.query
        .filter_by(user_id=user_id)
        .order_by(Prediction.created_at.desc())
        .all()
    )
    return jsonify([p.to_dict() for p in preds])

# ── Stats ──────────────────────────────────────────────────────────────────────
@app.route("/stats/<int:user_id>", methods=["GET"])
def stats(user_id):
    preds = Prediction.query.filter_by(user_id=user_id).all()
    if not preds:
        return jsonify({
            "total": 0, "risk_distribution": {},
            "avg_confidence": 0, "latest_risk": None,
            "avg_bp": 0, "avg_cholesterol": 0
        })

    risk_dist = {"Low": 0, "Moderate": 0, "High": 0, "Critical": 0}
    for p in preds:
        risk_dist[p.risk_level] = risk_dist.get(p.risk_level, 0) + 1

    return jsonify({
        "total":             len(preds),
        "risk_distribution": risk_dist,
        "avg_confidence":    round(sum(p.confidence for p in preds) / len(preds), 1),
        "latest_risk":       preds[-1].risk_level,
        "avg_bp":            round(sum(p.resting_bp for p in preds) / len(preds), 1),
        "avg_cholesterol":   round(sum(p.cholesterol for p in preds) / len(preds), 1),
        "high_risk_count":   sum(1 for p in preds if p.risk_level in ("High", "Critical")),
    })

# ── Run ────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
