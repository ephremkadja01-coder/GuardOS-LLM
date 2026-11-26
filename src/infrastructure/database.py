import aiosqlite
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../../data/guardos.db")

async def init_db():
    """Initialise la base de données SQLite et crée la table des logs si elle n'existe pas."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                user_id TEXT,
                status TEXT,
                latency_ms REAL,
                alerts TEXT
            )
        """)
        await db.commit()

async def log_transaction(user_id: str, status: str, latency_ms: float, alerts: list[str]):
    """Enregistre de manière asynchrone les métriques d'une requête analysée."""
    async with aiosqlite.connect(DB_PATH) as db:
        alerts_str = ", ".join(alerts) if alerts else "None"
        await db.execute(
            """
            INSERT INTO transactions (user_id, status, latency_ms, alerts)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, status, latency_ms, alerts_str)
        )
        await db.commit()