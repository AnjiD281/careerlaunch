import os

from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("JWT_ACCESS_TOKEN_EXPIRY_MINUTES", "30")
)
if not SECRET_KEY :
    raise RuntimeError("JWT_SECRET_KEY IS MISIING FROM .env")

def create_access_token(data: dict, expire_delta: timedelta | None=None) -> str : 
    to_encode = data.copy()

    expire = datetime.now(timezone.utc)+(
        expire_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm = ALGORITHM
    )

    return encoded_jwt