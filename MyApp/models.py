from sqlalchemy import Column, String, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship

from .database import Base


class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True,index=True)
    email = Column(String, nullable=False)
    password = Column(String, nullable=False)
    country = Column(String,nullable=False)

    player = relationship("FootballPlayer", back_populates="owner")

class FootballPlayer(Base):
    __tablename__ = "football_player"
    id = Column(Integer, primary_key=True,index=True)
    name = Column(String, nullable=False)
    position = Column(String, nullable=False)
    country = Column(String,nullable=False)
    team = Column(String,nullable=False)
    small_description =  Column(Text)
    goals = Column(Integer, nullable=False)
    assists = Column(Integer, nullable=False)

    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("Users", back_populates="player")


