from fastapi import FastAPI
from contextlib import asynccontextmanager

from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from exception.handlers import already_exists_exception_handler, not_found_exception_handler
from router import user, movie, actor, review
from core.startup import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Movie Catalog API", lifespan=lifespan)

    app.include_router(user.router)
    app.include_router(movie.router)
    app.include_router(actor.router)
    app.include_router(review.router)

    app.add_exception_handler(NotFoundException, not_found_exception_handler)
    app.add_exception_handler(AlreadyExistsException, already_exists_exception_handler)

    return app
