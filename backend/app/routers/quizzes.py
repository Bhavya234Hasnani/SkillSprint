from fastapi import APIRouter, HTTPException
from app.models import Quiz, AttemptRequest, AttemptResponse
from app.database import quizzes_db, correct_answers

router = APIRouter()

@router.get("/quizzes", response_model=list[Quiz])
def get_quizzes():
    return quizzes_db


@router.post("/quizzes/{quiz_id}/attempt", response_model=AttemptResponse)
def attempt_quiz(quiz_id: int, attempt: AttemptRequest):
    if quiz_id not in correct_answers:
        raise HTTPException(status_code=404, detail="Quiz not found")

    correct = correct_answers[quiz_id]
    total_questions = len(correct)
    score = 0

    for ans in attempt.answers:
        if ans.question_id and str(ans.question_id) in correct:
            if ans.selected_option == correct[str(ans.question_id)]:
                score += 1

    accuracy = round((score / total_questions) * 100, 2)
    feedback = (
        "Excellent work! Keep it up 🚀"
        if accuracy >= 80
        else "Good try! Review the concepts and try again 📘"
    )

    return AttemptResponse(
        user_id=attempt.user_id,
        quiz_id=quiz_id,
        score=score,
        accuracy=accuracy,
        feedback=feedback,
    )
