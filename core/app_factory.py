from fastapi import FastAPI
from contextlib import asynccontextmanager
from router import user
from core.startup import init_db


@asynccontextmanager
async def lifespan():
    init_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Movie Catalog API")

    app.include_router(user.router)

    return app
