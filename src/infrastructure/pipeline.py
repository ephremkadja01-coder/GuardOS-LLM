import time
import uuid
from src.infrastructure.database import log_transaction_metrics
# Imports futurs des modules de tes coéquipiers
# from src.defense.normalizer import normalize_text
# from src.safety.anonymizer import anonymize_data

async def run_security_pipeline(raw_prompt: str, client_ip: str = "127.0.0.1") -> dict:
    start_total = time.perf_counter()
    request_id = str(uuid.uuid4())
    alerts = []

    # Étape 1 : Normalisation (Soulymane)
    t0 = time.perf_counter()
    # normalized_text = normalize_text(raw_prompt)
    normalized_text = raw_prompt  # Simulation temporaire
    latency_security_ms = (time.perf_counter() - t0) * 1000

    # Étape 2 : Anonymisation / Conformité (Djafarou)
    t1 = time.perf_counter()
    # processed_text, pii_detected = anonymize_data(normalized_text)
    processed_text = normalized_text  # Simulation temporaire
    pii_detected = False
    latency_anonymization_ms = (time.perf_counter() - t1) * 1000

    status = "SAFE"
    is_blocked = 0
    block_reason = None

    if pii_detected:
        status = "ANONYMIZED"
        alerts.append("PII detected and masked")

    latency_total_ms = (time.perf_counter() - start_total) * 1000

    # Enregistrement automatique dans SQLite (database.py)
    await log_transaction_metrics({
        "request_id": request_id,
        "client_ip": client_ip,
        "target_model": "simulation-llm",
        "status_code": 200,
        "is_blocked": is_blocked,
        "block_reason": block_reason,
        "latency_security_ms": round(latency_security_ms, 2),
        "latency_anonymization_ms": round(latency_anonymization_ms, 2),
        "latency_llm_ms": 0.0,
        "latency_total_ms": round(latency_total_ms, 2)
    })

    return {
        "status": status,
        "processed_prompt": processed_text,
        "alerts": alerts
    }