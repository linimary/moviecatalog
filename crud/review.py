from sqlalchemy import and_
from sqlalchemy.orm import Session

from core.constants import REVIEW_ENTITY
from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import review as review_model
from schema.review import ReviewCreate
from crud.movie import get_movie
from crud.user import get_user


def create_review(db: Session, review_in: ReviewCreate):
    get_user(db, review_in.user_id)
    get_movie(db, review_in.movie_id)

    existing_review = db.query(review_model.Review).filter(
        and_(
            review_model.Review.user_id == review_in.user_id,
            review_model.Review.movie_id == review_in.movie_id,
            review_model.Review.comment == review_in.comment,
            review_model.Review.rating == review_in.rating
        )
    ).first()

    if existing_review:
        raise AlreadyExistsException(REVIEW_ENTITY)

    db_review = review_model.Review(**review_in.model_dump())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def get_reviews(db: Session, skip: int = 0, limit: int = 100):
    return db.query(review_model.Review).offset(skip).limit(limit).all()


def get_review(db: Session, review_id: int):
    review = db.query(review_model.Review).get(review_id)

    if not review:
        raise NotFoundException(REVIEW_ENTITY, review_id)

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
