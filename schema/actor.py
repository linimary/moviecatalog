from __future__ import annotations

import pydantic
from pydantic import BaseModel, model_validator
from typing import List
from datetime import date

from core.constants import BIRTHDATE_FIELD
from utils.validators import trim_strings, validate_past_date


class ActorBase(BaseModel):
    name: str
    birthdate: date

    @pydantic.field_validator("birthdate")
    @classmethod
    def birthdate_must_be_in_past(cls, v):
        return validate_past_date(v, BIRTHDATE_FIELD)

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
        return trim_strings(values)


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

    @pydantic.field_validator("birthdate")
    @classmethod
    def birthdate_must_be_in_past(cls, v):
        return validate_past_date(v, BIRTHDATE_FIELD)


class ActorInMovie(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


from schema.movie import MovieInActor

ActorRead.model_rebuild()
