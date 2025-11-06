from __future__ import annotations
from pydantic import BaseModel, model_validator
from typing import List, Optional

from core.constants import RELEASE_YEAR_FIELD
from utils.validators import trim_strings, validate_release_year


class MovieBase(BaseModel):
    title: str
    release_year: int
    genre: Optional[str] = None

    @model_validator(mode="after")
    def validate_release_year(cls, values):
        year = getattr(values, RELEASE_YEAR_FIELD)
        validate_release_year(year)
        return values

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

    @model_validator(mode="after")
    def validate_release_year(cls, values):
        year = getattr(values, RELEASE_YEAR_FIELD)
        validate_release_year(year)
        return values

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
        return trim_strings(values)


class MovieInActor(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True


from schema.actor import ActorInMovie

MovieRead.model_rebuild()
