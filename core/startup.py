from database import Base, engine
from model import user, movie, actor, review

def init_db():
    Base.metadata.create_all(bind=engine)
