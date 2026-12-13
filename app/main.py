from fastapi import FastAPI
from app.config import settings
from app.collector import router as collector

app = FastAPI(title="CSV export worker for the Pulse dashboard")
app.include_router(collector, prefix="/v1")


@app.get("/health")
async def health():
    return {"ok": True, "build": settings.build}
