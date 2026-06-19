import uuid
from typing import Optional, Any
from uuid import UUID

from exceptions import TripNotFoundError
from models import Trip, TripUpdate, TripDelete, TripCreate
from storage import read_data, write_data

#TODO updated_fields = employee.model_dump(exclude_none=True)

class TripService():
    def __init__(self):
        self.DATA_FILE = "vehicle_trips.json"
        
    def create_trip(self, new_trip: TripCreate) -> Trip:
        new_id: UUID = uuid.uuid4()
        new_values: dict[str, Any] = new_trip.model_dump(exclude_none=True)
        new_values["id"] = new_id
        trip: Trip = Trip.model_validate(new_values)
        return self.save_trip(trip)


    def get_trips(self) -> list[Trip]:
        """
        Gets the trips
        :return:
        """
        return read_data(self.DATA_FILE)

    def get_trip(self, trip_id: UUID) -> Trip:
        """
        Gets the requested trip or raises TripNotFoudnError
        :param trip_id: the id
        :raises TripNotFoundError: Trip not found
        :return:
        """
        for trip in self.get_trips():
            if trip.id == trip_id:
                return trip
        raise TripNotFoundError(trip_id)

    def save_trips(self, trips: list[Trip]) -> list[Trip]:
        """
        Saves the trips
        :param trips:
        :return:
        """
        write_data(self.DATA_FILE, trips)
        return trips
    
    def save_trip(self, trip: Trip) -> Trip:
        trips: list[Trip] = self.get_trips()
        trips.append(trip)
        self.save_trips(trips)
        return trip
    
    def delete_trip(self, to_delete: TripDelete) -> Trip:
        """

        :param to_delete:
        :raises TripNotFoundError: Trip not found
        :return:
        """
        trip: Trip = self.get_trip(to_delete.id)
        trips: list[Trip] = self.get_trips()
        trips.remove(trip)
        self.save_trips(trips)
        return trip


    def update_trip(self, trip_update: TripUpdate) -> Trip:
        """
        Updates the trip with the non-null params of trip_update or raises TripNotFoundError if there is no trip with the specified id
        :param trip_update:
        :raises TripNotFoundError: Trip not found
        :return: the updated trip
        """
        to_update: Trip = self.get_trip(trip_update.id)

        #TODO check, this should only update the non-None fields if I am reading the doc correctly
        to_update = to_update.model_validate(dict(trip_update))
        
        self.delete_trip(TripDelete(id=to_update.id))
        return self.save_trip(to_update)

