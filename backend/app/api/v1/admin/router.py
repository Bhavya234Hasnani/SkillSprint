from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.security import get_current_admin
from app.db.session import get_db
from app.models import Quiz, Skill, User, UserQuizResult

router = APIRouter(prefix="/api/v1/admin", tags=["Admin"])


@router.get("/users")
def list_users(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    users = db.query(User).order_by(User.created_at.desc()).all()
    return [
        {"id": u.id, "name": u.name, "email": u.email, "is_admin": u.is_admin, "created_at": u.created_at}
        for u in users
    ]


@router.get("/skills")
def manage_skills(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    skills = db.query(Skill).order_by(Skill.name.asc()).all()
    return [{"id": s.id, "name": s.name, "difficulty_level": s.difficulty_level} for s in skills]


@router.get("/analytics")
def analytics(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_quizzes = db.query(func.count(Quiz.id)).scalar() or 0

    # Top skills by participation
    subq = (
        db.query(Quiz.skill_id, func.count(UserQuizResult.id).label("attempts"))
        .join(UserQuizResult, UserQuizResult.quiz_id == Quiz.id, isouter=True)
        .group_by(Quiz.skill_id)
        .subquery()
    )
    rows = (
        db.query(Skill.name, subq.c.attempts)
        .join(subq, subq.c.skill_id == Skill.id)
        .order_by(subq.c.attempts.desc().nullslast())
        .limit(5)
        .all()
    )

    top_skills = [{"skill": r[0], "attempts": int(r[1] or 0)} for r in rows]

    return {
        "total_users": int(total_users),
        "total_quizzes": int(total_quizzes),
        "top_skills": top_skills,
    }
