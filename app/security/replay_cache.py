import time
from app.persistence.state_store import StateStore
from app.config import REPLAY_TTL_SECONDS

store = StateStore()

def check_and_store(jti: str):
    now = int(time.time())
    if store.exists(jti):
        raise Exception("REPLAY_DETECTED")
    store.save(jti, now + REPLAY_TTL_SECONDS)
