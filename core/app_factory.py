from fastapi import FastAPI
from contextlib import asynccontextmanager
from router import user
from core.startup import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Movie Catalog API", lifespan=lifespan)

    app.include_router(user.router)

    return app
