import pytest
import time
from app.security.replay_cache import check_and_store


def test_replay_is_detected():
    jti = f"replay-jti-{int(time.time())}"

    # First use → allowed
    check_and_store(jti)

    # Second use → must fail
    with pytest.raises(Exception):
        check_and_store(jti)
