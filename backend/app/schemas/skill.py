from __future__ import annotations

from pydantic import BaseModel, Field


class SkillCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: str | None = None
    difficulty_level: str = Field(default="Beginner")


class SkillOut(BaseModel):
    id: int
    name: str
    description: str | None
    difficulty_level: str

    model_config = {"from_attributes": True}
