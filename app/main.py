from fastapi import FastAPI
from app.routes import ingest, health, metrics

app = FastAPI(title="InsightBridge v4.0")

app.include_router(ingest.router)
app.include_router(health.router)
app.include_router(metrics.router)
