def enforce(payload):
    score = payload.get("score", 0)

    if score < 50:
        return {"decision": "DENY", "reason": "LOW_SCORE"}

    return {"decision": "ALLOW", "reason": "PASS"}
