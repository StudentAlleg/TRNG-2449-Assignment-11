from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from starlette import status

VALID_API_KEY = "api16"
api_key_header = APIKeyHeader(name="X-Api-Key", auto_error=True)

def verify_api_key_header(api_key: Annotated[str, Depends(api_key_header)]) -> str:
    if api_key != VALID_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    return api_key