# ❤️ Heart Disease Risk Predictor

> AI-powered cardiac risk assessment using Deep Learning (MLP Neural Network) + Flask + SQLite.

---

## 📌 Project Overview

**Heart Disease Risk Predictor** is a full-stack web application that uses a multi-layer neural network to predict a patient's cardiac risk level (**Low / Moderate / High / Critical**) based on clinical vitals like blood pressure, cholesterol, age, and heart rate.

This project demonstrates end-to-end Machine Learning deployment — from model training to a production-ready Flask REST API served to an interactive frontend.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 User Auth | Register, login, logout with hashed passwords |
| 🔮 Risk Prediction | Neural network predicts Low / Moderate / High / Critical |
| 📊 Dashboard | Statistics with Chart.js visualizations |
| 📋 History | Full log of all past assessments with filters |
| ⚡ Confidence Score | Model probability breakdown per risk class |
| ⚠️ Risk Flags | Key clinical risk factors highlighted per prediction |

---

## 🗂️ Folder Structure

```
heart-disease-risk-predictor/
├── model/
│   ├── train_model.py          # Neural network training script
│   ├── heart_model.pkl         # Saved model (after training)
│   ├── scaler.pkl              # StandardScaler artifact
│   └── label_encoder.pkl       # LabelEncoder artifact
│
├── backend/
│   ├── app.py                  # Flask REST API
│   ├── models.py               # SQLAlchemy DB models
│   ├── predictor.py            # ML inference module
│   └── database.db             # SQLite database (auto-created)
│
├── data/
│   └── heart_disease.csv       # Synthetic dataset (1200 records)
│
├── frontend/
│   ├── index.html              # Login page
│   ├── register.html           # Register page
│   ├── dashboard.html          # Stats dashboard
│   ├── predict.html            # Prediction form + result
│   ├── history.html            # Assessment history
│   ├── style.css               # Global dark-theme styles
│   └── script.js               # Shared JS utilities
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🧠 Model Architecture

```
Input (9 features)
       ↓
Dense(128, relu)
       ↓
Dense(64, relu)
       ↓
Dense(32, relu)
       ↓
Dense(16, relu)
       ↓
Dense(4, softmax)   ← Low, Moderate, High, Critical
```

**Training config:** Adam optimizer · Cross-entropy loss · Early stopping

---

## 📊 Dataset

File: `data/heart_disease.csv`

| Column | Description |
|---|---|
| age | Patient age (years) |
| gender | 0 = Female, 1 = Male |
| chest_pain_type | 0–3 (typical angina → asymptomatic) |
| resting_bp | Resting blood pressure (mmHg) |
| cholesterol | Serum cholesterol (mg/dL) |
| fasting_blood_sugar | 0 = ≤120 mg/dL, 1 = >120 mg/dL |
| max_heart_rate | Max heart rate achieved (bpm) |
| exercise_angina | 0 = No, 1 = Yes |
| oldpeak | ST depression induced by exercise |
| risk_level | Low / Moderate / High / Critical |

---

## 🚀 Installation & Running

### 1. Clone / Download the project
```
git clone https://github.com/Rohank077/heart-disease-risk-predictor.git
cd heart-disease-risk-predictor
```

### 2. Install dependencies
```
python -m pip install -r requirements.txt
```

### 3. Train the model
```
python model/train_model.py
```

### 4. Start the Flask server
```
python backend/app.py
```

### 5. Open in browser
```
http://localhost:5000
```

---

## 🔌 API Documentation

### POST `/register`
```json
{ "username": "john", "password": "secret123" }
```

### POST `/login`
```json
{ "username": "john", "password": "secret123" }
// Returns: { "user_id": 1, "username": "john" }
```

### POST `/predict`
```json
{
  "user_id": 1,
  "age": 58, "gender": 1, "chest_pain_type": 2,
  "resting_bp": 145, "cholesterol": 270,
  "fasting_blood_sugar": 0, "max_heart_rate": 142,
  "exercise_angina": 1, "oldpeak": 1.8
}
// Returns: { "risk_level": "High", "confidence": 82.3, "breakdown": {...}, "risk_flags": [...] }
```

### GET `/history/<user_id>`
Returns array of all past assessments.

### GET `/stats/<user_id>`
Returns dashboard statistics (risk distribution, averages, high-risk count).


---

## 🔮 Future Enhancements

- [ ] JWT-based authentication
- [ ] Export history as CSV/PDF
- [ ] Admin panel for model retraining
- [ ] Email alerts for Critical risk predictions
- [ ] Support for uploading real patient datasets
- [ ] Docker deployment

---

## 🧑‍💻 Tech Stack

- **Backend:** Flask, Flask-SQLAlchemy, SQLite, Werkzeug
- **ML:** Scikit-learn (MLPClassifier), Pandas, NumPy
- **Frontend:** HTML5, CSS3, Vanilla JS, Chart.js
- **Auth:** Password hashing via Werkzeug

---
