from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    release_year = Column(Integer, nullable=True)
    genre = Column(String, nullable=True)

    reviews = relationship("Review", back_populates="movie")

    actors = relationship(
        "Actor",
        secondary="movie_actors",
        back_populates="movies"
    )
