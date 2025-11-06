from typing import Optional

from pydantic import BaseModel, Field, model_validator

from core.constants import RATING_FIELD
from utils.validators import trim_strings, round_to_half


class ReviewBase(BaseModel):
    rating: float = Field(..., ge=1, le=5)
    comment: Optional[str] = None

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
        if isinstance(values, dict) and RATING_FIELD in values:
            values[RATING_FIELD] = round_to_half(float(values[RATING_FIELD]))
        return trim_strings(values)


class ReviewCreate(ReviewBase):
    user_id: int
    movie_id: int


class ReviewRead(ReviewBase):
    id: int
    user_id: int
    movie_id: int

    class Config:
        from_attributes = True


class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(..., ge=1, le=5)
    comment: Optional[str] = None

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
        if isinstance(values, dict) and RATING_FIELD in values:
            values[RATING_FIELD] = round_to_half(float(values[RATING_FIELD]))
        return trim_strings(values)
