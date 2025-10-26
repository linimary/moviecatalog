from sqlalchemy.orm import Session

from exception.NotFoundException import NotFoundException
from model import actor as actor_model
from schema.actor import ActorCreate
from typing import List


def get_actors(db: Session, skip: int = 0, limit: int = 100) -> List[actor_model.Actor]:
    return db.query(actor_model.Actor).offset(skip).limit(limit).all()


def get_actor(db: Session, actor_id: int):
    actor = db.query(actor_model.Actor).filter(actor_model.Actor.id == actor_id).first()
    if not actor:
        raise NotFoundException("Actor", actor_id)
    return actor


def create_actor(db: Session, actor_in: ActorCreate):
    db_actor = actor_model.Actor(**actor_in.dict())
    db.add(db_actor)
    db.commit()
    db.refresh(db_actor)
    return db_actor


def update_actor(db: Session, actor_id: int, update_data: dict):
    actor = get_actor(db, actor_id)
    if not actor:
        return None
    for key, value in update_data.items():
        setattr(actor, key, value)
    db.commit()
    db.refresh(actor)
    return actor


def delete_actor(db: Session, actor_id: int):
    actor = get_actor(db, actor_id)
    if not actor:
        return None
    db.delete(actor)
    db.commit()
    return actor


def add_actor_to_movie(db: Session, actor, movie):
    if actor not in movie.actors:
        movie.actors.append(actor)
        db.commit()
        db.refresh(movie)
    return movie
