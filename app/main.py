from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database import Base, engine
from app.api.v1 import users, posts, comments, extra
from app.routes import router as template_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Plataforma de Capacitación y Desarrollo",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")

app.include_router(users.router)
app.include_router(posts.router)
app.include_router(comments.router)
app.include_router(extra.router)
app.include_router(template_router)
