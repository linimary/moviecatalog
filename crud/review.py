from sqlalchemy.orm import Session
from model import review as review_model
from schema.review import ReviewCreate
from typing import List


def create_review(db: Session, review_in: ReviewCreate):
    db_review = review_model.Review(**review_in.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def get_reviews(db: Session, skip: int = 0, limit: int = 100) -> List[review_model.Review]:
    return db.query(review_model.Review).offset(skip).limit(limit).all()


def get_review(db: Session, review_id: int):
    return db.query(review_model.Review).filter(review_model.Review.id == review_id).first()


def update_review(db: Session, review_id: int, update_data: dict):
    review = get_review(db, review_id)
    if not review:
        return None
    for key, value in update_data.items():
        setattr(review, key, value)
    db.commit()
    db.refresh(review)
    return review


def delete_review(db: Session, review_id: int):
    review = get_review(db, review_id)
    if not review:
        return None
    db.delete(review)
    db.commit()
    return review


def create_review_for_movie(db: Session, review_data: ReviewCreate, movie_id: int, user_id: int) -> review_model.Review:
    db_review = review_model.Review(**review_data.dict(), movie_id=movie_id, user_id=user_id)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def get_reviews_for_movie(db: Session, movie_id: int) -> List[review_model.Review]:
    return db.query(review_model.Review).filter(review_model.Review.movie_id == movie_id).all()
