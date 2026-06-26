from fastapi import FastAPI

from app.utils.logger import logger
from app.utils.config import settings


app = FastAPI(
    title="Multi-Agent RAG System",
    description="Production-grade Multi-Agent RAG backend using FastAPI",
    version="1.0.0"
)


@app.on_event("startup")
async def startup_event():
    logger.info("Application startup initiated")
    logger.info(f"Weather city configured: {settings.WEATHER_CITY}")
    logger.info("Application startup completed")


@app.get("/")
async def root():
    logger.info("Root endpoint called")

    return {
        "message": "Multi-Agent RAG System Running"
    }


@app.get("/health")
async def health_check():
    logger.info("Health check endpoint called")

    return {
        "status": "healthy",
        "service": "multi-agent-rag",
        "version": "1.0.0"
    }