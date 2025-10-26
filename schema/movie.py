# from pydantic import BaseModel
# from typing import List, Optional
#
# from schema.actor import ActorRead
#
#
# class MovieBase(BaseModel):
#     title: str
#     release_year: Optional[int] = None
#     genre: Optional[str] = None
#
#
# class MovieCreate(MovieBase):
#     pass
#
#
# class MovieRead(MovieBase):
#     id: int
#     actors: List["ActorRead"] = []
#
#     class Config:
#         from_attributes = True
#
#
# class MovieUpdate(BaseModel):
#     title: str | None = None
#     release_year: int | None = None
#     genre: str | None = None

from __future__ import annotations
from pydantic import BaseModel
from typing import List, Optional


class MovieBase(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: Optional[str] = None


class MovieCreate(MovieBase):
    pass


class MovieRead(MovieBase):
    id: int
    actors: List["ActorRead"] = []

    class Config:
        from_attributes = True


class MovieUpdate(BaseModel):
    title: str | None = None
    release_year: int | None = None
    genre: str | None = None


from schema.actor import ActorRead

MovieRead.model_rebuild()
