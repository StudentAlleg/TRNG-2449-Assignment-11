from fastapi import APIRouter, Depends

from auth import verify_api_key_header
from tripservice import TripService
from models import Trip, TripCreate

router = APIRouter()
trip_service: TripService = TripService()

@router.get(
    "/trips",
    response_model=list[Trip],
    status_code=200,
    summary="Retrieves all trips",
    description="Retrieves all stored trips. Does not require authentication.",
    tags = ["Trips"],
)
async def get_trips() -> list[Trip]:
    """

    :return:
    """
    return trip_service.get_trips()

@router.post(
    "/trips",
    response_model = Trip,
    status_code = 201,
    summary="Creates a trip",
    description="Creates a new trip. Requires authentication. Returns the created trip.",
    responses={
        401: {"description": "Unauthorized - Invalid API Key"}
    },
    tags = ["Trips"],
)
async def create_trip(trip: TripCreate, api_key: str = Depends(verify_api_key_header)) -> Trip:
    return trip_service.create_trip(trip)


