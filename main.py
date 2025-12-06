from fastapi import FastAPI
from routes.evidence_routes import router as evidence_router

app = FastAPI(
    title="EviGuard: Digital Evidence Chain-of-Custody System",
    version="0.2.0",
    description="Backend for secure evidence chain-of-custody."
)

app.include_router(evidence_router)
