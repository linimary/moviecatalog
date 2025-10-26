from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schema.review import ReviewCreate, ReviewRead, ReviewUpdate
from crud import review as crud_review
from crud import movie as crud_movie
from database import get_db

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("/", response_model=ReviewRead)
def create_review(review_in: ReviewCreate, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, review_in.movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return crud_review.create_review(db, review_in)


@router.get("/", response_model=List[ReviewRead])
def list_reviews(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_review.get_reviews(db, skip=skip, limit=limit)


@router.get("/{review_id}", response_model=ReviewRead)
def get_review(review_id: int, db: Session = Depends(get_db)):
    review = crud_review.get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.put("/{review_id}", response_model=ReviewRead)
def update_review(review_id: int, review_in: ReviewUpdate, db: Session = Depends(get_db)):
    review = crud_review.get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    update_data = review_in.model_dump(exclude_unset=True)
    return crud_review.update_review(db, review, update_data)


@router.delete("/{review_id}", response_model=dict)
def delete_review(review_id: int, db: Session = Depends(get_db)):
    review = crud_review.get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    crud_review.delete_review(db, review)
    return {"detail": "Review deleted successfully"}


@router.get("/movie/{movie_id}", response_model=List[ReviewRead])
def get_reviews_by_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return crud_review.get_reviews_by_movie(db, movie_id)
