from pydantic import BaseModel
from typing import List

from schema.movie import MovieRead


class ActorBase(BaseModel):
    name: str


class ActorCreate(ActorBase):
    pass


class ActorRead(ActorBase):
    id: int
    movies: List["MovieRead"] = []

    class Config:
        from_attributes = True
