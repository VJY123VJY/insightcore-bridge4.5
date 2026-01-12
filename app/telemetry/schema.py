def telemetry_event(decision, reason):
    return {
        "version": "v1.0",
        "decision": decision,
        "reason": reason,
        "timestamp": int(__import__("time").time())
    }
