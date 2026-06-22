from typing import Annotated, Any
from uuid import UUID
import os

import pandas
from fastapi import APIRouter, Depends
from starlette import status
from starlette.responses import FileResponse

from auth import verify_api_key_header
from tripservice import TripService
from models import Trip, TripCreate, TripUpdate

router = APIRouter()
trip_service: TripService = TripService()

#TODO find a better place for this
TRIP_NOT_FOUND_RESPONSE = {
      "description": "Trip not found",
      "content": {
          "application/json": {
              "schema": {
                  "type": "object",
                  "properties": {
                      "error": {
                          "type": "object",
                          "properties": {
                              "code": {"type": "integer", "example": 404},
                              "type": {"type": "string", "example": "TripNotFound"},
                              "message": {"type": "string", "example": "No trip found with id: `<uuid>`"}
                          }
                      }
                  }
              }
          }
      }
  }

UNAUTHORIZED_RESPONSE = {
    "description": "Invalid API key"
}

@router.get(
    "/trips",
    response_model=list[Trip],
    status_code=200,
    summary="Retrieves all trips",
    description="Retrieves all stored trips. Does not require authentication. Returns a list of all trips.",
    tags = ["Trips"],
)
async def get_trips() -> list[Trip]:
    return trip_service.get_trips()

@router.get(
    "/trips/{trip_id}",
    response_model=Trip,
    status_code=200,
    summary="Retrieves specified trip",
    description="Retrieves the specified trip. Does not require authentication. Returns the specified trip.",
    tags = ["Trips"],
    responses={
        status.HTTP_404_NOT_FOUND: TRIP_NOT_FOUND_RESPONSE,
    },
)
async def get_trip(trip_id: UUID) -> Trip:
    return trip_service.get_trip(trip_id)


@router.post(
    "/trips",
    response_model=Trip,
    status_code=201,
    summary="Creates a trip",
    description="Creates a new trip. Requires authentication. Returns the created trip.",
    responses={
        status.HTTP_401_UNAUTHORIZED: UNAUTHORIZED_RESPONSE,
    },
    tags=["Trips"],
)
async def create_trip(trip: TripCreate, api_key: Annotated[str, Depends(verify_api_key_header)]) -> Trip:
    return trip_service.create_trip(trip)

@router.patch(
    "/trips",
    response_model=Trip,
    status_code=200,
    summary="Updates a trip",
    description="Updates an existing trip. Requires authentication. Returns the updated trip.",
    responses={
        status.HTTP_401_UNAUTHORIZED: UNAUTHORIZED_RESPONSE,
        status.HTTP_404_NOT_FOUND: TRIP_NOT_FOUND_RESPONSE,
    },
    tags=["Trips"],
)
async def update_trip(trip: TripUpdate, api_key: Annotated[str, Depends(verify_api_key_header)]) -> Trip:
    return trip_service.update_trip(trip)

@router.delete(
    "/trips/{trip_id}",
    response_model=Trip,
    status_code=200,
    summary="Deletes a trip",
    description="Deletes an existing trip. Requires authentication. Returns the deleted trip.",
    responses={
        status.HTTP_401_UNAUTHORIZED: UNAUTHORIZED_RESPONSE,
        status.HTTP_404_NOT_FOUND: TRIP_NOT_FOUND_RESPONSE,
    },
    tags=["Trips"],
)
async def delete_trip(trip_id: UUID, api_key: Annotated[str, Depends(verify_api_key_header)]) -> Trip:
    return trip_service.delete_trip(trip_id)

@router.get(
    "/export/csv",
    response_class=FileResponse,
    status_code=200,
    summary="Returns trips as CSV",
    description="Returns trips as a CSV file. Does not require authentication. Returns a CSV file.",
    tags=["Trips", "CSV"],
)
async def get_export_csv():
    data_path = os.path.join(os.path.dirname(__file__), "data")
    json_path = os.path.join(data_path, "vehicle_trips.json")
    temp_path: str = os.path.join(data_path, "temp", "trip_data.csv")
    with open(temp_path, "w") as temp_out, open(json_path, "r") as json_in:
        df: pandas.DataFrame = pandas.read_json(json_in)
        df.dropna()
        df.to_csv(temp_out, index=False)
        return FileResponse(temp_path, media_type="text/csv")