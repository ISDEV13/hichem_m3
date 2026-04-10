# =============================================================================
#  POINT D'ENTRÉE DE L'API  (FastAPI)
#  Lancement :  uvicorn main:app --reload
#  Docs auto :  http://127.0.0.1:8000/docs
# =============================================================================

from fastapi import FastAPI
from routes import personnes, prets

app = FastAPI(
    title="API Crédit",
    description="API REST pour gérer les personnes et leurs prêts.",
    version="1.0.0",
)

# ── Enregistrement des routes ──────────────────────────────────────────────────

app.include_router(personnes.router)   # préfixe : /personnes
app.include_router(prets.router)       # préfixe : /prets
