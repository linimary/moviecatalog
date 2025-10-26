from fastapi import Request
from fastapi.responses import JSONResponse

from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException


async def not_found_exception_handler(request: Request, exc: NotFoundException):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


async def already_exists_exception_handler(request: Request, exc: AlreadyExistsException):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )
