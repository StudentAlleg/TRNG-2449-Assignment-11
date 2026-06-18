from datetime import time
from uuid import UUID

from pydantic import Field, BaseModel


class TripCreate(BaseModel):
    route: str = Field(min_length=2, max_length=50)
    origin: str = Field(min_length=2, max_length=24)
    destination: str = Field(min_length=2, max_length=24)
    start_time: time
    end_time: time

class Trip(BaseModel):
    id: UUID
    route: str = Field(min_length = 2, max_length = 50)
    origin: str = Field(min_length=2, max_length=24)
    destination: str = Field(min_length=2, max_length=24)
    start_time: time
    end_time: time
