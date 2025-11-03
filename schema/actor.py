from __future__ import annotations

import pydantic
from pydantic import BaseModel
from typing import List
from datetime import date


class ActorBase(BaseModel):
    name: str
    birthdate: date

    @pydantic.field_validator("birthdate")
    @classmethod
    def birthdate_must_be_in_past(cls, v):
        if v >= date.today():
            raise ValueError("Birthdate must be in the past")
        return v


class ActorCreate(ActorBase):
    pass


class ActorRead(ActorBase):
    id: int
    movies: List["MovieInActor"] = []

    class Config:
        from_attributes = True


class ActorUpdate(BaseModel):
    name: str | None = None
    birthdate: date | None = None


class ActorInMovie(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


from schema.movie import MovieInActor

ActorRead.model_rebuild()
