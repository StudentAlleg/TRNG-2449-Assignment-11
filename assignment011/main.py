import logging

from fastapi import FastAPI
from requests import Request
from starlette import status
from starlette.responses import JSONResponse

from routers import router
from exceptions import TripNotFoundError, TripAlreadyExistsError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

app = FastAPI(title="Trips API")
app.include_router(router)


@app.exception_handler(TripNotFoundError)
async def trip_not_found_handler(request: Request, exc: TripNotFoundError):
    logger.warning(exc.message)
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": {
                "code": status.HTTP_404_NOT_FOUND,
                "type": "TripNotFound",
                "message": exc.message,
            }
        }
    )


@app.exception_handler(TripAlreadyExistsError)
async def trip_already_exists_handler(request: Request, exc: TripNotFoundError):
    logger.warning(exc.message)
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": {
                "code": status.HTTP_400_BAD_REQUEST,
                "type": "TripAlreadyExists",
                "message": exc.message,
            }
        }
    )
