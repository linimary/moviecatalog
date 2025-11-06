from sqlalchemy import and_
from sqlalchemy.orm import Session

from core.constants import ACTOR_ENTITY, BIRTHDATE_FIELD, NAME_FIELD
from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import actor as actor_model
from schema.actor import ActorCreate


def create_actor(db: Session, actor_in: ActorCreate):
    existing_actor = _actor_exists(db, actor_in.name, actor_in.birthdate)
    if existing_actor:
        raise AlreadyExistsException(ACTOR_ENTITY)

    db_actor = actor_model.Actor(
        name=actor_in.name,
        birthdate=actor_in.birthdate
    )

    db.add(db_actor)
    db.commit()
    db.refresh(db_actor)
    return db_actor


def get_actors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(actor_model.Actor).offset(skip).limit(limit).all()


def get_actor(db: Session, actor_id: int):
    actor = db.query(actor_model.Actor).get(actor_id)

    if not actor:
        raise NotFoundException(ACTOR_ENTITY, actor_id)

    return actor


def update_actor(db: Session, actor_id: int, update_data: dict):
    actor = get_actor(db, actor_id)

    name = update_data.get(NAME_FIELD, actor.name)
    birthdate = update_data.get(BIRTHDATE_FIELD, actor.birthdate)

    existing_actor = _actor_exists(db, name, birthdate)
    if existing_actor:
        raise AlreadyExistsException(ACTOR_ENTITY)

    for key, value in update_data.items():
        setattr(actor, key, value)
    db.commit()
    db.refresh(actor)
    return actor


def delete_actor(db: Session, actor_id: int):
    actor = get_actor(db, actor_id)
    db.delete(actor)
    db.commit()
    return actor

def _actor_exists(db: Session, name: str, birthdate):
    return db.query(actor_model.Actor).filter(
        and_(
            actor_model.Actor.name == name,
            actor_model.Actor.birthdate == birthdate
        )
    ).first()