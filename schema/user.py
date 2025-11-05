from datetime import date

import pydantic
from pydantic import BaseModel, EmailStr, model_validator

from core.constants import BIRTHDATE_FIELD
from utils.validators import trim_strings, validate_past_date


class UserBase(BaseModel):
    email: EmailStr
    full_name: str | None = None
    birthdate: date | None = None

    @pydantic.field_validator("birthdate")
    @classmethod
    def birthdate_must_be_in_past(cls, v):
        return validate_past_date(v, BIRTHDATE_FIELD)

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
        return trim_strings(values)


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    full_name: str | None = None
    birthdate: date | None = None

    @pydantic.field_validator("birthdate")
    @classmethod
    def birthdate_must_be_in_past(cls, v):
        return validate_past_date(v, BIRTHDATE_FIELD)
