import sqlite3
from app.config import STATE_DB

class StateStore:
    def __init__(self):
        self.conn = sqlite3.connect(STATE_DB, check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS replay (jti TEXT PRIMARY KEY, exp INTEGER)"
        )

    def exists(self, jti):
        cur = self.conn.execute("SELECT 1 FROM replay WHERE jti=?", (jti,))
        return cur.fetchone() is not None

    def save(self, jti, exp):
        self.conn.execute("INSERT OR IGNORE INTO replay VALUES (?,?)", (jti, exp))
        self.conn.commit()
