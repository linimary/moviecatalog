from sqlalchemy import or_
from sqlalchemy.orm import Session

from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import review as review_model
from schema.review import ReviewCreate
from typing import List


def create_review(db: Session, review_in: ReviewCreate):
    existing_review = db.query(review_model.Review).filter(
        or_(
            review_model.Review.title == review_in.title,
            review_model.Review.user_id == review_in.user_id,
            review_model.Review.movie_id == review_in.movie_id
        )
    ).first()

    if existing_review:
        raise AlreadyExistsException("Review")

    db_review = review_model.Review(**review_in.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def get_reviews(db: Session, skip: int = 0, limit: int = 100):
    return db.query(review_model.Review).offset(skip).limit(limit).all()


def get_review(db: Session, review_id: int):
    review = db.query(review_model.Review).get(review_id)

    if not review:
        raise NotFoundException("Review", review_id)

    return review


def update_review(db: Session, review_id: int, update_data: dict):
    review = get_review(db, review_id)

    for key, value in update_data.items():
        setattr(review, key, value)

    db.commit()
    db.refresh(review)
    return review


def delete_review(db: Session, review_id: int):
    review = get_review(db, review_id)
    db.delete(review)
    db.commit()
    return review


def create_review_for_movie(db: Session, review_data: ReviewCreate, movie_id: int, user_id: int) -> review_model.Review:
    db_review = review_model.Review(**review_data.model_dump(), movie_id=movie_id, user_id=user_id)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def get_reviews_for_movie(db: Session, movie_id: int) -> List[review_model.Review]:
    return db.query(review_model.Review).filter(review_model.Review.movie_id == movie_id).all()
