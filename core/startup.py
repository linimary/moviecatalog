from database import Base, engine
import model.user

def init_db():
    Base.metadata.create_all(bind=engine)
