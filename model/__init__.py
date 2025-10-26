from .user import User
from .movie import Movie
from .actor import Actor
from .review import Review

from database import Base
from sqlalchemy import Table, Column, Integer, ForeignKey

movie_actors = Table(
    "movie_actors",
    Base.metadata,
    Column("movie_id", Integer, ForeignKey("movies.id")),
    Column("actor_id", Integer, ForeignKey("actors.id"))
)
