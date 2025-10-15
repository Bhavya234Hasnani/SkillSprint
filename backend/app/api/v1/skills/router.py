from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_admin, get_current_user
from app.db.session import get_db
from app.models import Skill
from app.schemas.skill import SkillCreate, SkillOut

router = APIRouter(prefix="/api/v1", tags=["Skills"])


@router.get("/skills", response_model=list[SkillOut])
def list_skills(db: Session = Depends(get_db)):
    return db.query(Skill).order_by(Skill.name.asc()).all()


@router.post("/skills", response_model=SkillOut, status_code=201)
def create_skill(payload: SkillCreate, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    existing = db.query(Skill).filter(Skill.name.ilike(payload.name)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Skill already exists")
    skill = Skill(name=payload.name, description=payload.description, difficulty_level=payload.difficulty_level)
    db.add(skill)
    db.commit()
    db.refresh(skill)
    return skill


@router.get("/skills/{skill_id}", response_model=SkillOut)
def get_skill(skill_id: int, db: Session = Depends(get_db)):
    skill = db.query(Skill).get(skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    return skill


@router.delete("/skills/{skill_id}", status_code=204)
def delete_skill(skill_id: int, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    skill = db.query(Skill).get(skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    db.delete(skill)
    db.commit()
    return None
