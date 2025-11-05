from typing import Optional

from pydantic import BaseModel, Field, model_validator

from utils.validators import trim_strings


class ReviewBase(BaseModel):
    rating: Optional[float] = Field(None, le=5)
    comment: Optional[str] = None

    @model_validator(mode="before")
    def trim_strings_validator(cls, values):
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
    rating: Optional[float] = Field(None, le=5)
    comment: Optional[str] = None
