from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.ml_service import predict_performance, recommend_skills

router = APIRouter(prefix="/api/v1/ml", tags=["ML"])


@router.get("/recommend/{user_id}")
def recommend(user_id: int, db: Session = Depends(get_db)):
    recs = recommend_skills(db, user_id=user_id, top_n=3)
    return {"user_id": user_id, "recommendations": recs}


@router.get("/predict/{user_id}")
def predict(user_id: int, db: Session = Depends(get_db)):
    pred = predict_performance(db, user_id=user_id)
    return {"user_id": user_id, **pred}
