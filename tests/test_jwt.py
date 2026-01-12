import time
import pytest
import jwt

from app.security.jwt_validator import validate_jwt
from app.config import JWT_SECRET, JWT_ALGO


def test_valid_jwt_passes():
    payload = {
        "jti": "jwt-valid-1",
        "iat": int(time.time()),
        "exp": int(time.time()) + 60
    }

    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGO)
    decoded = validate_jwt(token)

    assert decoded["jti"] == "jwt-valid-1"


def test_expired_jwt_fails_closed():
    payload = {
        "jti": "jwt-expired-1",
        "iat": int(time.time()) - 120,
        "exp": int(time.time()) - 60
    }

    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGO)

    with pytest.raises(Exception):
        validate_jwt(token)
