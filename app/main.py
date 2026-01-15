from fastapi import FastAPI
from app.logging_utils import get_logger
from app.storage import save_health_check, get_health_checks

app = FastAPI(title="Backend Assignment")

logger = get_logger("main")

@app.get("/health/live")
def health_live():
    logger.info("Health check endpoint called")
    save_health_check("live")
    return {"status": "live"}

@app.get("/health/history")
def health_history():
    logger.info("Health history requested")
    return get_health_checks()
