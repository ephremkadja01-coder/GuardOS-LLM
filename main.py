from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.infrastructure.pipeline import run_security_pipeline

app = FastAPI(
    title="GuardOS-LLM API",
    description="Passerelle Backend orchestrant la défense (Soulymane) et la sécurité (Djafarou)",
    version="1.0.0"
)

# 1. Format des données attendues en entrée (depuis l'UI)
class PromptRequest(BaseModel):
    prompt: str

# 2. Format des données renvoyées en sortie
class PipelineResponse(BaseModel):
    status: str
    processed_prompt: str
    alerts: list[str]

@app.get("/")
def health_check():
    return {"statut": "En ligne", "service": "GuardOS-LLM API"}

# 3. Votre route principale qui déclenche tout le pipeline
@app.post("/api/process", response_model=PipelineResponse)
async def process_prompt(request: PromptRequest):
    try:
        # Appel asynchrone de votre pipeline
        resultat = await run_security_pipeline(request.prompt)
        return PipelineResponse(**resultat)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur interne du pipeline : {str(e)}")