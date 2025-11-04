from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from crud import actor as crud_actor
from crud import movie as crud_movie
from database import get_db
from schema.movie import MovieCreate, MovieRead, MovieUpdate
from schema.review import ReviewRead

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.post("", response_model=MovieRead)
def create_movie(movie_in: MovieCreate, db: Session = Depends(get_db)):
    return crud_movie.create_movie(db, movie_in)


@router.get("", response_model=List[MovieRead])
def list_movies(genre: str = None, release_year: int = None, db: Session = Depends(get_db)):
    return crud_movie.get_movies(db, genre=genre, release_year=release_year)


@router.get("/{movie_id}", response_model=MovieRead)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, movie_id)
    return movie


@router.put("/{movie_id}", response_model=MovieRead)
def update_movie(movie_id: int, movie_in: MovieUpdate, db: Session = Depends(get_db)):
    update_data = movie_in.model_dump(exclude_unset=True)
    return crud_movie.update_movie(db, movie_id, update_data)


@router.delete("/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    return crud_movie.delete_movie(db, movie_id)


@router.get("/actor/{actor_id}", response_model=List[MovieRead])
def get_movies_by_actor(actor_id: int, db: Session = Depends(get_db)):
    return crud_movie.get_movies_by_actor(db, actor_id)


@router.post("/{movie_id}/actors/{actor_id}", response_model=dict)
def add_actor_to_movie(movie_id: int, actor_id: int, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, movie_id)
    actor = crud_actor.get_actor(db, actor_id)

    crud_movie.add_actor_to_movie(db, movie, actor)
    return {"detail": "Actor associated with movie"}


@router.get("/{movie_id}/reviews", response_model=List[ReviewRead])
def get_reviews_for_movie(
        movie_id: int,
        db: Session = Depends(get_db)
):
    return crud_movie.get_reviews_for_movie(db, movie_id)
