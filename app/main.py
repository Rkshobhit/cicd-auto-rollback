from fastapi import FastAPI
from fastapi.responses import JSONResponse
from datetime import datetime, timezone
import os

app = FastAPI(title="CI/CD Auto Rollback Demo")

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
START_TIME = datetime.now(timezone.utc)

@app.get("/")
async def root():
    return {"message": "CI/CD Auto Rollback Demo", "version": APP_VERSION}

@app.get("/health")
async def health():
    uptime = (datetime.now(timezone.utc) - START_TIME).seconds
    return JSONResponse(content={
        "status": "healthy",
        "version": APP_VERSION,
        "uptime_seconds": uptime
    }, status_code=200)

@app.get("/health/live")
async def liveness():
    return {"status": "alive"}

@app.get("/health/ready")
async def readiness():
    return JSONResponse(content={"status": "ready", "version": APP_VERSION}, status_code=200)

@app.get("/api/items")
async def get_items():
    return {"items": ["item_1", "item_2", "item_3"], "version": APP_VERSION}
