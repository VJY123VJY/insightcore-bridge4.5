from fastapi import APIRouter, Header, HTTPException
from app.security.jwt_validator import validate_jwt
from app.security.replay_cache import check_and_store
from app.enforcement.decision_engine import enforce
from app.telemetry.schema import telemetry_event
from app.telemetry.logger import log

router = APIRouter()

@router.post("/ingest")
def ingest(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(401, "NO_AUTH")

    token = authorization.replace("Bearer ", "")
    payload = validate_jwt(token)
    check_and_store(payload["jti"])

    result = enforce(payload)
    log(telemetry_event(result["decision"], result["reason"]))

    if result["decision"] != "ALLOW":
        raise HTTPException(403, "DENIED")

    return {"status": "ACCEPTED"}
