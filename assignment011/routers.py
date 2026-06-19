from fastapi import APIRouter

from tripservice import TripService
from models import Trip

router = APIRouter()
trip_service: TripService = TripService()

@router.get(
    "/trips",
    response_model=list[Trip],
    status_code=200,
    summary="Retrieves all trips",
    description="Retrieves all stored trips. Does not require authentication.",
)
async def get_trips() -> list[Trip]:
    """

    :return:
    """
    return trip_service.get_trips()
