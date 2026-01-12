import jwt
import time
from app.config import JWT_SECRET, JWT_ALGO, CLOCK_DRIFT_SECONDS

def validate_jwt(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            JWT_SECRET,
            algorithms=[JWT_ALGO],
            options={"require": ["exp", "iat"]},
            leeway=CLOCK_DRIFT_SECONDS
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("JWT_EXPIRED")
    except Exception:
        raise Exception("JWT_INVALID")
