from sqlalchemy import and_
from sqlalchemy.orm import Session

from core.constants import REVIEW_ENTITY, RATING_FIELD, USER_ID_FIELD, MOVIE_ID_FIELD, COMMENT_FIELD
from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import review as review_model
from schema.review import ReviewCreate
from crud.movie import get_movie
from crud.user import get_user


def create_review(db: Session, review_in: ReviewCreate):
    get_user(db, review_in.user_id)
    get_movie(db, review_in.movie_id)

    existing_review = _review_exists(
        db,
        review_in.user_id,
        review_in.movie_id,
        review_in.comment,
        review_in.rating
    )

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

    user_id = update_data.get(USER_ID_FIELD, review.user_id)
    movie_id = update_data.get(MOVIE_ID_FIELD, review.movie_id)
    comment = update_data.get(COMMENT_FIELD, review.comment)
    rating = update_data.get(RATING_FIELD, review.rating)

    existing_review = _review_exists(
        db,
        user_id,
        movie_id,
        comment,
        rating
    )

    if existing_review:
        raise AlreadyExistsException(REVIEW_ENTITY)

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


def _review_exists(db: Session, user_id: int, movie_id: int, comment: str, rating: float):
    return db.query(review_model.Review).filter(
        and_(
            review_model.Review.user_id == user_id,
            review_model.Review.movie_id == movie_id,
            review_model.Review.comment == comment,
            review_model.Review.rating == rating
        )
    ).first()
