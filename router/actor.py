from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from crud import actor as crud_actor
from database import get_db
from schema.actor import ActorCreate, ActorRead, ActorUpdate

router = APIRouter(prefix="/actors", tags=["Actors"])


@router.post("/", response_model=ActorRead)
def create_actor(actor_in: ActorCreate, db: Session = Depends(get_db)):
    return crud_actor.create_actor(db, actor_in)


@router.get("/", response_model=List[ActorRead])
def list_actors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_actor.get_actors(db, skip=skip, limit=limit)


@router.get("/{actor_id}", response_model=ActorRead)
def get_actor(actor_id: int, db: Session = Depends(get_db)):
    actor = crud_actor.get_actor(db, actor_id)
    return actor


@router.put("/{actor_id}", response_model=ActorRead)
def update_actor(actor_id: int, actor_in: ActorUpdate, db: Session = Depends(get_db)):
    update_data = actor_in.model_dump(exclude_unset=True)
    return crud_actor.update_actor(db, actor_id, update_data)


@router.delete("/{actor_id}", response_model=ActorRead)
def delete_actor(actor_id: int, db: Session = Depends(get_db)):
    return crud_actor.delete_actor(db, actor_id)
