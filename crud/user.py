from sqlalchemy.orm import Session

from core.constants import EMAIL_FIELD, USER_ENTITY
from exception.AlreadyExistsException import AlreadyExistsException
from exception.NotFoundException import NotFoundException
from model import user as user_model, User
from schema.user import UserCreate


def create_user(db: Session, user_in: UserCreate):
    existing_user = db.query(User).filter(User.email == user_in.email).first()

    if existing_user:
        raise AlreadyExistsException(USER_ENTITY)

    db_user = user_model.User(
        email=user_in.email,
        full_name=user_in.full_name,
        birthdate=user_in.birthdate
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
        raise NotFoundException(USER_ENTITY, user_id)

    return user


def update_user(db: Session, user_id: int, update_data: dict):
    user = get_user(db, user_id)

    if EMAIL_FIELD in update_data:
        if _email_exists(db, update_data[EMAIL_FIELD], user_id):
            raise AlreadyExistsException(USER_ENTITY + " with this email")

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


def _email_exists(db: Session, email: str, exclude_user_id: int) -> bool:
    return db.query(db.query(User).filter(
        User.email == email,
        User.id != exclude_user_id
    ).exists()).scalar()
