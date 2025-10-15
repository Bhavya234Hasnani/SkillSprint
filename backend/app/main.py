from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.db.base import Base
from app.db.session import engine
from app.api.v1.auth.router import router as auth_router
from app.api.v1.skills.router import router as skills_router
from app.api.v1.quizzes.router import router as quizzes_router
from app.api.v1.progress.router import router as progress_router
from app.api.v1.ml.router import router as ml_router
from app.api.v1.admin.router import router as admin_router


settings = get_settings()
app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    # Create tables if not using migrations
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(auth_router)
app.include_router(skills_router)
app.include_router(quizzes_router)
app.include_router(progress_router)
app.include_router(ml_router)
app.include_router(admin_router)
