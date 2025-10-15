from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd
from sqlalchemy.orm import Session

from app.models import Skill, Quiz, UserQuizResult


MODELS_DIR = Path(__file__).resolve().parent / "models"
RECOMMENDER_PATH = MODELS_DIR / "skill_recommender.pkl"
PERFORMANCE_PATH = MODELS_DIR / "performance_predictor.pkl"


def _load_model(path: Path) -> Any | None:
    if path.exists():
        try:
            return joblib.load(path)
        except Exception:
            return None
    return None


def recommend_skills(db: Session, user_id: int, top_n: int = 3) -> list[dict]:
    # gather historical performance
    results = (
        db.query(UserQuizResult)
        .filter(UserQuizResult.user_id == user_id)
        .all()
    )

    # Fallback heuristic if no model
    if not results:
        # Recommend easiest skills or those with most quizzes
        rows = (
            db.query(Skill)
            .all()
        )
        return [
            {"skill_id": s.id, "skill_name": s.name, "confidence": 0.5}
            for s in rows[:top_n]
        ]

    # Prepare features
    df = pd.DataFrame([
        {
            "quiz_id": r.quiz_id,
            "score": r.score,
            "total": r.total_questions,
            "accuracy": r.accuracy,
        }
        for r in results
    ])

    model = _load_model(RECOMMENDER_PATH)
    if model is None:
        # Heuristic: recommend skills with lowest average accuracy -> needs practice
        quiz_ids = df["quiz_id"].unique().tolist()
        quizzes = db.query(Quiz).filter(Quiz.id.in_(quiz_ids)).all()
        skill_to_scores: dict[int, list[float]] = {}
        for r in results:
            quiz = next((q for q in quizzes if q.id == r.quiz_id), None)
            if not quiz:
                continue
            skill_to_scores.setdefault(quiz.skill_id, []).append(float(r.accuracy))
        scored = [
            (skill_id, sum(v) / max(len(v), 1)) for skill_id, v in skill_to_scores.items()
        ]
        scored.sort(key=lambda x: x[1])
        out = []
        for skill_id, avg_acc in scored[:top_n]:
            skill = db.query(Skill).get(skill_id)
            out.append({
                "skill_id": skill_id,
                "skill_name": skill.name if skill else str(skill_id),
                "confidence": max(0.3, 1.0 - (avg_acc / 100.0)),
            })
        # If fewer than top_n, fill from remaining skills
        if len(out) < top_n:
            remaining = db.query(Skill).all()
            seen = {o["skill_id"] for o in out}
            for s in remaining:
                if s.id in seen:
                    continue
                out.append({"skill_id": s.id, "skill_name": s.name, "confidence": 0.4})
                if len(out) >= top_n:
                    break
        return out[:top_n]

    # If model exists, predict
    # Assuming model has a .recommend(user_features, top_n) API
    try:
        recs = model.recommend(df, top_n=top_n)
        # Map to skills if needed
        return recs
    except Exception:
        return []


def predict_performance(db: Session, user_id: int) -> dict:
    results = (
        db.query(UserQuizResult)
        .filter(UserQuizResult.user_id == user_id)
        .order_by(UserQuizResult.submitted_at.asc())
        .all()
    )
    if not results:
        return {"trend": "unknown", "expected_accuracy": 50.0}

    df = pd.DataFrame([
        {"accuracy": r.accuracy} for r in results
    ])

    model = _load_model(PERFORMANCE_PATH)
    if model is None:
        # Simple moving average and trend
        expected = float(df["accuracy"].rolling(window=min(3, len(df))).mean().iloc[-1])
        trend = "up" if len(df) > 1 and df["accuracy"].iloc[-1] >= df["accuracy"].iloc[0] else "down"
        return {"trend": trend, "expected_accuracy": round(expected, 2)}

    try:
        pred = float(model.predict(df)[-1])
        trend = "up" if pred >= df["accuracy"].mean() else "down"
        return {"trend": trend, "expected_accuracy": round(pred, 2)}
    except Exception:
        return {"trend": "unknown", "expected_accuracy": 50.0}
