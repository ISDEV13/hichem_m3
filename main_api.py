from fastapi import FastAPI
from routes import personnes, prets

app = FastAPI(
    title="API Crédit",
    description="API REST pour gérer les personnes et leurs prêts.",
    version="1.0.0",
)

app.include_router(personnes.router)
app.include_router(prets.router)
