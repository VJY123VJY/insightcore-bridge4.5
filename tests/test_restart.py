from app.persistence.state_store import StateStore


def test_replay_persists_after_restart():
    jti = "restart-jti-1"

    # Simulate first run
    store_1 = StateStore()
    store_1.save(jti, 9999999999)

    # Simulate process restart (new instance)
    store_2 = StateStore()

    assert store_2.exists(jti) is True
