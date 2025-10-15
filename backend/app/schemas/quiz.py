from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field


class QuestionCreate(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)
    options: list[str] = Field(..., min_length=2)
    correct_answer_index: int
    explanation: str | None = None


class QuizCreate(BaseModel):
    title: str
    skill_id: int
    questions: list[QuestionCreate]


class QuestionOut(BaseModel):
    id: int
    text: str
    options: list[str]

    model_config = {"from_attributes": True}


class QuizOut(BaseModel):
    id: int
    title: str
    skill_id: int
    questions: list[QuestionOut]

    model_config = {"from_attributes": True}


class AnswerItem(BaseModel):
    question_id: int
    selected_index: int


class QuizSubmitRequest(BaseModel):
    answers: list[AnswerItem]


class AnswerFeedback(BaseModel):
    question_id: int
    correct: bool
    correct_index: int
    explanation: str | None = None


class QuizSubmitResponse(BaseModel):
    score: int
    total_questions: int
    accuracy: float
    feedback: list[AnswerFeedback]
    improvement_tips: list[str]
