from __future__ import annotations

from pydantic import BaseModel


class ProgressUpdateRequest(BaseModel):
    user_id: int


class SkillProgress(BaseModel):
    skill_id: int
    skill_name: str
    quizzes_completed: int
    average_score: float
    mastery_level: str


class ProgressResponse(BaseModel):
    user_id: int
    overall_average_score: float
    total_quizzes: int
    skills: list[SkillProgress]
