import logging

from fastapi import FastAPI
from requests import Request, JSONDecodeError
from starlette import status
from starlette.responses import JSONResponse

from routers import router
from exceptions import TripNotFoundError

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
