from pydantic import BaseModel, ConfigDict


class RoomCreate(BaseModel):
   room_no: str
   price: int
   room_type_id: int