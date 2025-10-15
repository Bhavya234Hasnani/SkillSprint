from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.models import Question, Quiz, Skill, UserQuizResult
from app.schemas.quiz import (
    AnswerFeedback,
    QuizCreate,
    QuizOut,
    QuizSubmitRequest,
    QuizSubmitResponse,
)

router = APIRouter(prefix="/api/v1", tags=["Quizzes"])


@router.post("/quiz/create", response_model=QuizOut, status_code=201)
def create_quiz(payload: QuizCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # Allow any authenticated user to create quizzes; adjust to admin if needed
    skill = db.query(Skill).get(payload.skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")

    quiz = Quiz(title=payload.title, skill_id=payload.skill_id)
    db.add(quiz)
    db.flush()

    for q in payload.questions:
        db.add(
            Question(
                quiz_id=quiz.id,
                text=q.text,
                options=q.options,
                correct_answer_index=q.correct_answer_index,
                explanation=q.explanation,
            )
        )

    db.commit()
    db.refresh(quiz)
    return quiz


@router.get("/quiz/{quiz_id}", response_model=QuizOut)
def get_quiz(quiz_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    quiz = db.query(Quiz).get(quiz_id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz


@router.post("/quiz/{quiz_id}/submit", response_model=QuizSubmitResponse)
def submit_quiz(
    quiz_id: int,
    payload: QuizSubmitRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    quiz = db.query(Quiz).get(quiz_id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    questions = db.query(Question).filter(Question.quiz_id == quiz_id).all()
    if not questions:
        raise HTTPException(status_code=400, detail="Quiz has no questions")

    question_map = {q.id: q for q in questions}
    score = 0
    feedback_items: list[AnswerFeedback] = []

    for answer in payload.answers:
        question = question_map.get(answer.question_id)
        if not question:
            continue
        is_correct = int(answer.selected_index) == int(question.correct_answer_index)
        if is_correct:
            score += 1
        feedback_items.append(
            AnswerFeedback(
                question_id=question.id,
                correct=is_correct,
                correct_index=question.correct_answer_index,
                explanation=question.explanation,
            )
        )

    total_questions = len(questions)
    accuracy = round((score / total_questions) * 100.0, 2)

    # Store result
    result = UserQuizResult(
        user_id=user.id,
        quiz_id=quiz.id,
        score=score,
        total_questions=total_questions,
        accuracy=accuracy,
        details={
            "answers": [a.model_dump() for a in feedback_items],
        },
    )
    db.add(result)
    db.commit()

    # Improvement tips (basic for now)
    tips = [
        "Review questions you got wrong and read explanations.",
        "Practice consistently to improve retention.",
        "Focus on weaker topics first.",
    ]

    return QuizSubmitResponse(
        score=score,
        total_questions=total_questions,
        accuracy=accuracy,
        feedback=feedback_items,
        improvement_tips=tips,
    )


@router.get("/user/{user_id}/results")
def user_results(user_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # Users can only view their own results unless admin
    if user.id != user_id and not user.is_admin:
        raise HTTPException(status_code=403, detail="Forbidden")
    rows = db.query(UserQuizResult).filter(UserQuizResult.user_id == user_id).all()
    return [
        {
            "quiz_id": r.quiz_id,
            "score": r.score,
            "total_questions": r.total_questions,
            "accuracy": r.accuracy,
            "submitted_at": r.submitted_at,
        }
        for r in rows
    ]
