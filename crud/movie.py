from typing import List

from sqlalchemy import and_
from sqlalchemy.orm import Session

from core.constants import MOVIE_ENTITY, ACTOR_ENTITY, RELEASE_YEAR_FIELD, TITLE_FIELD
from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import movie as movie_model, actor as actor_model, review as review_model
from schema.movie import MovieCreate


def create_movie(db: Session, movie_in: MovieCreate):
    existing_movie = _movie_exists(db, movie_in.title, movie_in.release_year)

    if existing_movie:
        raise AlreadyExistsException(MOVIE_ENTITY)

    db_movie = movie_model.Movie(
        title=movie_in.title,
        genre=movie_in.genre,
        release_year=movie_in.release_year
    )

    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie


def get_movies(db: Session, skip: int = 0, limit: int = 100, genre: str = None, release_year: int = None) -> List[
    movie_model.Movie]:
    filters = []

    if genre:
        filters.append(movie_model.Movie.genre == genre)

    if release_year:
        filters.append(movie_model.Movie.release_year == release_year)

    query = db.query(movie_model.Movie).filter(*filters)
    return query.offset(skip).limit(limit).all()


def get_movie(db: Session, movie_id: int):
    movie = db.query(movie_model.Movie).get(movie_id)

    if not movie:
        raise NotFoundException(MOVIE_ENTITY, movie_id)

    return movie


def update_movie(db: Session, movie_id: int, update_data: dict):
    movie = get_movie(db, movie_id)

    title = update_data.get(TITLE_FIELD, movie.title)
    release_year = update_data.get(RELEASE_YEAR_FIELD, movie.release_year)

    existing_movie = _movie_exists(db, title, release_year)
    if existing_movie and existing_movie.id != movie_id:
        raise AlreadyExistsException(MOVIE_ENTITY)

    for key, value in update_data.items():
        setattr(movie, key, value)

    db.commit()
    db.refresh(movie)
    return movie


def delete_movie(db: Session, movie_id: int):
    movie = get_movie(db, movie_id)
    db.query(review_model.Review).filter(review_model.Review.movie_id == movie_id).delete()
    db.delete(movie)
    db.commit()
    return movie


def add_actor_to_movie(db: Session, movie, actor):
    if actor not in movie.actors:
        movie.actors.append(actor)
        db.commit()
        db.refresh(movie)
    return movie


def get_movies_by_actor(db: Session, actor_id: int):
    actor = db.query(actor_model.Actor).get(actor_id)

    if not actor:
        raise NotFoundException(ACTOR_ENTITY, actor_id)

    return actor.movies


def get_reviews_for_movie(db: Session, movie_id: int) -> List['review_model.Review']:
    movie = db.query(movie_model.Movie).get(movie_id)

    if not movie:
        raise NotFoundException(MOVIE_ENTITY, movie_id)

    return db.query(review_model.Review).filter(review_model.Review.movie_id == movie_id).all()


def _movie_exists(db: Session, title: str, release_year: int):
    return db.query(movie_model.Movie).filter(
        and_(
            movie_model.Movie.title == title,
            movie_model.Movie.release_year == release_year
        )
    ).first()
