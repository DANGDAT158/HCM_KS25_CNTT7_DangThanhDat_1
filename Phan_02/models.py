from sqlalchemy import Column, Integer, String, Float
from database import Base

class RoomTypeModel(Base):
    __tablename__ = "room_types"
    room_type_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=True)

class RoomModel(Base):
    __tablename__ = "rooms"
    id = Column(Integer, primary_key=True, autoincrement=True)
    room_no = Column(String(10), unique=True, nullable=True)
    price = Column(Float, nullable=True)
    room_type_id = Column(Integer)