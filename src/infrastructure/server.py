from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import time

# Imports futurs de tes autres fichiers (à décommenter quand ils seront prêts)
# from src.infrastructure.database import init_db, log_transaction
# from src.infrastructure.pipeline import run_security_pipeline

# 1. Cycle de vie du serveur (Initialisation de la BDD au démarrage)
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Démarrage : création des tables SQLite si inexistantes
    # await init_db()
    print("🚀 GuardOS LLM Server démarré et prêt.")
    yield
    # Arrêt : fermeture propre des connexions
    print("🛑 Arrêt du serveur GuardOS LLM.")

app = FastAPI(
    title="GuardOS LLM Proxy",
    description="Middleware asynchrone d'interception et de sécurisation des flux LLM",
    version="1.0.0",
    lifespan=lifespan
)

# 2. Contrats de données (Schémas JSON d'entrée et de sortie)
class LLMRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="La requête destinée au LLM")
    user_id: str | None = Field(default="anonymous", description="Identifiant de l'émetteur")

class GuardOSResponse(BaseModel):
    status: str          # "SAFE", "ANONYMIZED", ou "BLOCKED"
    processed_prompt: str
    latency_ms: float
    alerts: list[str] = []

# 3. Routes HTTP (Endpoints)
@app.get("/health")
async def health_check():
    """Vérifie que le serveur répond correctement."""
    return {"status": "online", "service": "GuardOS LLM"}

@app.post("/v1/proxy", response_model=GuardOSResponse)
async def intercept_prompt(request: LLMRequest):
    """Point d'entrée principal : reçoit le JSON, lance le pipeline et mesure le temps."""
    start_time = time.perf_counter()
    
    try:
        # Ici, tu appelleras ton pipeline (Soulymane -> Djafarou)
        # result = await run_security_pipeline(request.prompt)
        
        # Simulation temporaire en attendant le code de Soulymane et Djafarou :
        processed_text = request.prompt
        status = "SAFE"
        alerts = []

        # Calcul précis de la latence en millisecondes
        latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

        # Enregistrement asynchrone en base de données (non-bloquant)
        # await log_transaction(request.user_id, status, latency_ms, alerts)

        return GuardOSResponse(
            status=status,
            processed_prompt=processed_text,
            latency_ms=latency_ms,
            alerts=alerts
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur interne du proxy : {str(e)}")