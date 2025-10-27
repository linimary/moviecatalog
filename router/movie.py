from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schema.movie import MovieCreate, MovieRead, MovieUpdate
from crud import movie as crud_movie
from crud import actor as crud_actor
from database import get_db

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

    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    return movie


@router.put("/{movie_id}", response_model=MovieRead)
def update_movie(movie_id: int, movie_in: MovieUpdate, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, movie_id)

    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    update_data = movie_in.model_dump(exclude_unset=True)
    return crud_movie.update_movie(db, movie_id, update_data)


@router.delete("/{movie_id}", response_model=dict)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, movie_id)

    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    crud_movie.delete_movie(db, movie)
    return {"detail": "Movie deleted successfully"}


@router.get("/actor/{actor_id}", response_model=List[MovieRead])
def get_movies_by_actor(actor_id: int, db: Session = Depends(get_db)):
    actor = crud_actor.get_actor(db, actor_id)

    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")

    return crud_movie.get_movies_by_actor(db, actor_id)


@router.post("/{movie_id}/actors/{actor_id}", response_model=dict)
def add_actor_to_movie(movie_id: int, actor_id: int, db: Session = Depends(get_db)):
    movie = crud_movie.get_movie(db, movie_id)
    actor = crud_actor.get_actor(db, actor_id)

    if not movie or not actor:
        raise HTTPException(status_code=404, detail="Movie or Actor not found")

    crud_movie.add_actor_to_movie(db, movie, actor)
    return {"detail": "Actor associated with movie"}
