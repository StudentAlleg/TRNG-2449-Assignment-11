from abc import ABC
from uuid import UUID

class TripError(Exception, ABC):
    def __init__(self, trip_id: UUID):
        self.trip_id = trip_id
        self.message = None

class TripNotFoundError(TripError):
    def __init__(self, trip_id: UUID):
        super().__init__(trip_id)
        self.message = f"No trip found with id: `{self.trip_id}`"

class TripAlreadyExistsError(TripError):
    def __init__(self, trip_id: UUID):
        super().__init__(trip_id)
        self.message = f"Trip `{self.trip_id}` already exists"