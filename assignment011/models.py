from datetime import time
from typing import Optional
from uuid import UUID

from pydantic import Field, BaseModel


class TripCreate(BaseModel):
    route: str = Field(min_length=2, max_length=50)
    origin: str = Field(min_length=2, max_length=24)
    destination: str = Field(min_length=2, max_length=24)
    start_time: time
    end_time: time

class TripUpdate(BaseModel):
    id: UUID
    route: Optional[str] = Field(min_length=2, max_length=50)
    origin: Optional[str] = Field(min_length=2, max_length=24)
    destination: Optional[str] = Field(min_length=2, max_length=24)
    start_time: Optional[time] = None
    end_time: Optional[time] = None
    
class TripDelete(BaseModel):
    id: UUID

class Trip(BaseModel):
    id: UUID
    route: str = Field(min_length = 2, max_length = 50)
    origin: str = Field(min_length=2, max_length=24)
    destination: str = Field(min_length=2, max_length=24)
    start_time: time
    end_time: time
