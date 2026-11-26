import aiosqlite
from pathlib import Path
from typing import Dict, Any

DB_PATH = Path("data/guardos_metrics.db")

async def init_db() -> None:
    """Initialise la base de données SQLite locale et configure la concurrence."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    async with aiosqlite.connect(DB_PATH) as db:
        # Optimisations critiques pour la concurrence asynchrone
        await db.execute("PRAGMA journal_mode=WAL;")
        await db.execute("PRAGMA synchronous=NORMAL;")
        await db.execute("PRAGMA busy_timeout=5000;")
        
        # Création de la table des métriques de transaction
        await db.execute("""
            CREATE TABLE IF NOT EXISTS transaction_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                request_id TEXT UNIQUE NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                client_ip TEXT,
                target_model TEXT,
                status_code INTEGER NOT NULL,
                is_blocked BOOLEAN NOT NULL DEFAULT 0,
                block_reason TEXT,
                latency_security_ms REAL NOT NULL,
                latency_anonymization_ms REAL NOT NULL,
                latency_llm_ms REAL NOT NULL,
                latency_total_ms REAL NOT NULL
            );
        """)
        
        # Index pour accélérer les futures requêtes analytiques (Data Science)
        await db.execute("""
            CREATE INDEX IF NOT EXISTS idx_timestamp 
            ON transaction_metrics(timestamp);
        """)
        
        await db.commit()

async def log_transaction(metrics: Dict[str, Any]) -> None:
    """Enregistre les métriques de manière transactionnelle et asynchrone."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("PRAGMA busy_timeout=5000;")
        await db.execute("""
            INSERT INTO transaction_metrics (
                request_id, client_ip, target_model, status_code,
                is_blocked, block_reason, latency_security_ms,
                latency_anonymization_ms, latency_llm_ms, latency_total_ms
            ) VALUES (
                :request_id, :client_ip, :target_model, :status_code,
                :is_blocked, :block_reason, :latency_security_ms,
                :latency_anonymization_ms, :latency_llm_ms, :latency_total_ms
            )
        """, metrics)
        await db.commit()