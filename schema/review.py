from pydantic import BaseModel
from typing import Optional


class ReviewBase(BaseModel):
    rating: Optional[float] = None
    comment: Optional[str] = None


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
    rating: int | None = None
    comment: str | None = None
