from fastapi import FastAPI
from app.routers import quizzes

app = FastAPI()


app.include_router(quizzes.router, tags=["Quizzes"])
