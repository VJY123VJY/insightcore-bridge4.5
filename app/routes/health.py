from fastapi import APIRouter
import time

start_time = time.time()
router = APIRouter()

@router.get("/health")
def health():
    return {
        "status": "ok",
        "uptime": int(time.time() - start_time)
    }
