from fastapi import APIRouter

router = APIRouter()

@router.get("/metrics")
def metrics():
    return {
        "replay_cache": "active",
        "rate_limit": "enforced",
        "scoring": "enabled"
    }
