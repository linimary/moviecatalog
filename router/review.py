from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from crud import review as crud_review
from database import get_db
from schema.review import ReviewCreate, ReviewRead, ReviewUpdate

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("", response_model=ReviewRead)
def create_review(review_in: ReviewCreate, db: Session = Depends(get_db)):
    return crud_review.create_review(db, review_in)


@router.get("", response_model=List[ReviewRead])
def list_reviews(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_review.get_reviews(db, skip=skip, limit=limit)


@router.get("/{review_id}", response_model=ReviewRead)
def get_review(review_id: int, db: Session = Depends(get_db)):
    return crud_review.get_review(db, review_id)


@router.put("/{review_id}", response_model=ReviewRead)
def update_review(review_id: int, review_in: ReviewUpdate, db: Session = Depends(get_db)):
    update_data = review_in.model_dump(exclude_unset=True)
    return crud_review.update_review(db, review_id, update_data)


@router.delete("/{review_id}", status_code=204)
def delete_review(review_id: int, db: Session = Depends(get_db)):
    return crud_review.delete_review(db, review_id)


@router.post("/movie/{movie_id}/user/{user_id}", response_model=ReviewRead)
def create_review_for_movie(
        movie_id: int,
        user_id: int,
        review_in: ReviewCreate,
        db: Session = Depends(get_db)
):
    return crud_review.create_review_for_movie(db, review_in, movie_id, user_id)


@router.get("/movie/{movie_id}/reviews", response_model=List[ReviewRead])
def get_reviews_for_movie(
        movie_id: int,
        db: Session = Depends(get_db)
):
    return crud_review.get_reviews_for_movie(db, movie_id)
