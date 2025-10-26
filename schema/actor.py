# from pydantic import BaseModel
# from typing import List
#
# from schema.movie import MovieRead
#
#
# class ActorBase(BaseModel):
#     name: str
#
#
# class ActorCreate(ActorBase):
#     pass
#
#
# class ActorRead(ActorBase):
#     id: int
#     movies: List["MovieRead"] = []
#
#     class Config:
#         from_attributes = True
#
#
# class ActorUpdate(BaseModel):
#     name: str | None = None

from __future__ import annotations
from pydantic import BaseModel
from typing import List

class ActorBase(BaseModel):
    name: str

class ActorCreate(ActorBase):
    pass

class ActorRead(ActorBase):
    id: int
    movies: List["MovieRead"] = []

    class Config:
        from_attributes = True

class ActorUpdate(BaseModel):
    name: str | None = None

from schema.movie import MovieRead

ActorRead.model_rebuild()
