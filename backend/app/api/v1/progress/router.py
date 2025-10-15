from __future__ import annotations

from statistics import mean

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.models import Quiz, Skill, UserQuizResult
from app.schemas.progress import ProgressResponse, SkillProgress

router = APIRouter(prefix="/api/v1", tags=["Progress"])


@router.get("/progress/{user_id}", response_model=ProgressResponse)
def get_progress(user_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.id != user_id and not user.is_admin:
        raise HTTPException(status_code=403, detail="Forbidden")

    results = db.query(UserQuizResult).filter(UserQuizResult.user_id == user_id).all()
    if not results:
        return ProgressResponse(user_id=user_id, overall_average_score=0.0, total_quizzes=0, skills=[])

    quizzes = {r.quiz_id for r in results}
    quiz_rows = db.query(Quiz).filter(Quiz.id.in_(quizzes)).all()
    quiz_map = {q.id: q for q in quiz_rows}

    skill_to_scores: dict[int, list[float]] = {}
    skill_to_counts: dict[int, int] = {}

    for r in results:
        q = quiz_map.get(r.quiz_id)
        if not q:
            continue
        skill_to_scores.setdefault(q.skill_id, []).append(float(r.accuracy))
        skill_to_counts[q.skill_id] = skill_to_counts.get(q.skill_id, 0) + 1

    skills_out: list[SkillProgress] = []
    for skill_id, scores in skill_to_scores.items():
        skill = db.query(Skill).get(skill_id)
        avg_score = round(mean(scores), 2) if scores else 0.0
        level = "Beginner"
        if avg_score >= 80:
            level = "Expert"
        elif avg_score >= 50:
            level = "Intermediate"
        skills_out.append(
            SkillProgress(
                skill_id=skill_id,
                skill_name=skill.name if skill else str(skill_id),
                quizzes_completed=skill_to_counts.get(skill_id, 0),
                average_score=avg_score,
                mastery_level=level,
            )
        )

    overall_average = round(mean([float(r.accuracy) for r in results]), 2)

    return ProgressResponse(
        user_id=user_id,
        overall_average_score=overall_average,
        total_quizzes=len(results),
        skills=skills_out,
    )


@router.post("/progress/update")
def update_progress(user_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # Placeholder: progress is computed from results; no-op endpoint for now
    if user.id != user_id and not user.is_admin:
        raise HTTPException(status_code=403, detail="Forbidden")
    return {"status": "ok"}
