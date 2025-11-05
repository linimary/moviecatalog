from __future__ import annotations
from pydantic import BaseModel, model_validator
from typing import List, Optional

from utils.validators import trim_strings


class MovieBase(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: Optional[str] = None

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
        return trim_strings(values)


class MovieCreate(MovieBase):
    pass


class MovieRead(MovieBase):
    id: int
    actors: Optional[List["ActorInMovie"]] = None

    class Config:
        from_attributes = True


class MovieUpdate(BaseModel):
    title: str | None = None
    release_year: int | None = None
    genre: str | None = None


class MovieInActor(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True


from schema.actor import ActorInMovie

MovieRead.model_rebuild()
