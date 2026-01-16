from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    password = Column(String)


class Kit(Base):
    __tablename__ = "kits"

    kit_id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)


class Purchase(Base):
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True)
    kit_id = Column(Integer)
    school_id = Column(Integer)
    quantity = Column(Integer, nullable=False, default=1)
    time = Column(DateTime, default=datetime.datetime.utcnow)