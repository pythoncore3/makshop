from datetime import datetime, timedelta, timezone
from typing import Any
from pydantic import EmailStr
import jwt
from jwt.exceptions import InvalidTokenError

SECRET_KEY = "change-this-to-a-long-random-secret-key"
ALGORITHM = "HS256"




def create_access_token(
    email:EmailStr,
    extra_claims: dict[str, Any] | None = None,
) -> str:

    payload: dict[str, Any] = {
        "sub": email,
        "exp": datetime.now(timezone.utc) + (timedelta(minutes=30)),
        "iat": datetime.now(timezone.utc),
    }
    if extra_claims:
        payload.update(extra_claims)

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)





def decode_access_token(token: str) -> dict[str, Any]:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except InvalidTokenError as exc:
        raise ValueError("Invalid or expired token") from exc




