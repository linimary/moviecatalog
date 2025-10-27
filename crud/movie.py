from sqlalchemy.orm import Session
from model import movie as movie_model, actor as actor_model
from schema.movie import MovieCreate
from typing import List


def create_movie(db: Session, movie_in: MovieCreate):
    db_movie = movie_model.Movie(**movie_in.dict())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie


def get_movies(db: Session, skip: int = 0, limit: int = 100, genre: str = None, release_year: int = None) -> List[
    movie_model.Movie]:
    query = db.query(movie_model.Movie)
    if genre:
        query = query.filter(movie_model.Movie.genre == genre)
    if release_year:
        query = query.filter(movie_model.Movie.release_year == release_year)
    return query.offset(skip).limit(limit).all()


def get_movie(db: Session, movie_id: int):
    movie = db.query(movie_model.Movie).filter(movie_model.Movie.id == movie_id).first()
    if not movie:
        raise ValueError(f"Movie with id {movie_id} not found")
    return movie


def update_movie(db: Session, movie_id: int, update_data: dict):
    movie = get_movie(db, movie_id)
    if not movie:
        return None
    for key, value in update_data.items():
        setattr(movie, key, value)
    db.commit()
    db.refresh(movie)
    return movie


def delete_movie(db: Session, movie_id: int):
    movie = get_movie(db, movie_id)
    if not movie:
        return None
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
    actor = db.query(actor_model.Actor).filter(actor_model.Actor.id == actor_id).first()
    if not actor:
        raise ValueError(f"Actor with id {actor_id} not found")

    return actor.movies
