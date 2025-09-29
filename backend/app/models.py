from pydantic import BaseModel
from typing import List

class Quiz(BaseModel):
    id: int
    title: str
    category: str
    question_count: int

class QuestionAnswer(BaseModel):
    question_id: int
    selected_option: str

class AttemptRequest(BaseModel):
    user_id: int
    quiz_id: int
    answers: List[QuestionAnswer]

class AttemptResponse(BaseModel):
    user_id: int
    quiz_id: int
    score: int
    accuracy: float
    feedback: str
