from sqlalchemy import or_
from sqlalchemy.orm import Session

from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import user as user_model, User
from schema.user import UserCreate


def create_user(db: Session, user_in: UserCreate):
    existing_user = db.query(User).filter(
        or_(User.username == user_in.username, User.email == user_in.email)
    ).first()

    if existing_user:
        raise AlreadyExistsException("User")

    db_user = user_model.User(
        username=user_in.username,
        email=user_in.email,
        full_name=user_in.full_name
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(user_model.User).offset(skip).limit(limit).all()


def get_user(db, user_id):
    user = db.query(User).get(user_id)

    if not user:
        raise NotFoundException("User", user_id)

    return user


def update_user(db: Session, user_id: int, update_data: dict):
    user = get_user(db, user_id)

    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    db.delete(user)
    db.commit()
    return user
