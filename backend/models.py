from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id         = db.Column(db.Integer, primary_key=True)
    username   = db.Column(db.String(80), unique=True, nullable=False)
    password   = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    predictions = db.relationship("Prediction", backref="user", lazy=True)


class Prediction(db.Model):
    __tablename__ = "predictions"
    id                 = db.Column(db.Integer, primary_key=True)
    user_id            = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    age                = db.Column(db.Integer)
    gender             = db.Column(db.Integer)
    chest_pain_type    = db.Column(db.Integer)
    resting_bp         = db.Column(db.Integer)
    cholesterol        = db.Column(db.Integer)
    fasting_blood_sugar= db.Column(db.Integer)
    max_heart_rate     = db.Column(db.Integer)
    exercise_angina    = db.Column(db.Integer)
    oldpeak            = db.Column(db.Float)
    risk_level         = db.Column(db.String(20))
    confidence         = db.Column(db.Float)
    created_at         = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id":                  self.id,
            "age":                 self.age,
            "gender":              "Male" if self.gender == 1 else "Female",
            "chest_pain_type":     self.chest_pain_type,
            "resting_bp":          self.resting_bp,
            "cholesterol":         self.cholesterol,
            "fasting_blood_sugar": self.fasting_blood_sugar,
            "max_heart_rate":      self.max_heart_rate,
            "exercise_angina":     "Yes" if self.exercise_angina == 1 else "No",
            "oldpeak":             self.oldpeak,
            "risk_level":          self.risk_level,
            "confidence":          self.confidence,
            "created_at":          self.created_at.strftime("%d %b %Y, %I:%M %p"),
        }
