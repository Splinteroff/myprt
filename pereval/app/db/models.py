from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String(100), unique=True, nullable=False)
    fam = Column(String(50), nullable=False)
    name = Column(String(50), nullable=False)
    otc = Column(String(50))
    phone = Column(String(20), nullable=False)
    perevals = relationship("Pereval", back_populates="user")


class Pereval(Base):
    __tablename__ = "pereval_added"
    id = Column(Integer, primary_key=True)
    beauty_title = Column(String(255), nullable=False)
    title = Column(String(255), nullable=False)
    other_titles = Column(String(255))
    connect = Column(String(255))
    add_time = Column(DateTime, default=datetime.utcnow)
    status = Column(String(10), default="new")

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    coords_id = Column(Integer, ForeignKey("coords.id"), nullable=False)
    level_id = Column(Integer, ForeignKey("levels.id"), nullable=False)

    user = relationship("User", back_populates="perevals")
    coords = relationship("Coords")
    level = relationship("Level")
    images = relationship("Image", back_populates="pereval")