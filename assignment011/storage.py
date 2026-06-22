import json
import os.path
from typing import Any

from pydantic import BaseModel

from models import Trip


def read_data(filepath: str) -> list[Trip]:
    """
    Gets the data
    :param filepath:
    :return:
    """
    if filepath is None:
        return []

    path: str = os.path.join(os.path.dirname(__file__), "data", filepath)
    with open(path, "r") as f:
        try:
            trips: list[Trip] = []
            trips_json: list[dict[str, Any]] = json.load(f)
            for trip_json in trips_json:
                trip: Trip = Trip.model_validate(trip_json)
                trips.append(trip)
            return trips

        except FileNotFoundError:
            return []


#   - check if the file exists at the given path
#   - if it does not exist, return an empty list
#   - if it does, open it and load the contents as JSON
#   - return the loaded data


def write_data(filepath, data: list[Trip]):
    path: str = os.path.join(os.path.dirname(__file__), "data", filepath)

    json_data: list[dict[str, Any]] = [trip.model_dump(mode="json", ) for trip in data]


    with open(path, "w") as f:
        json.dump(json_data, f)


#   - open the file at the given path in write mode
#   - serialise 'data' as JSON and write it to the file

