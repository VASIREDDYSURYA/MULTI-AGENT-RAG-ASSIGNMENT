from fastapi import FastAPI, Depends

from app.utils.logger import logger
from app.utils.config import settings

from app.auth.auth_service import initialize_database
from app.api.dependencies import get_current_user

from app.api.routes.auth import router as auth_router
from app.api.routes.chat import router as chat_router
from app.api.routes.weather import router as weather_router
from app.api.routes.todo import router as todo_router

from fastapi.exceptions import (
    RequestValidationError
)

from app.utils.exceptions import (
    validation_exception_handler,
    global_exception_handler
)


app = FastAPI(
    title="Multi-Agent RAG System",
    description="Production-grade Multi-Agent RAG backend using FastAPI",
    version="1.0.0"
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)

# Register API Routers
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(weather_router)
app.include_router(todo_router)


@app.on_event("startup")
async def startup_event():
    logger.info("Application startup initiated")

    initialize_database()

    logger.info(
        "Authentication database initialized"
    )

    logger.info(
        f"Weather city configured: "
        f"{settings.WEATHER_CITY}"
    )

    logger.info(
        "Application startup completed"
    )


@app.get("/")
async def root():
    logger.info(
        "Root endpoint called"
    )

    return {
        "message":
        "Multi-Agent RAG System Running"
    }


@app.get("/health")
async def health_check():
    logger.info(
        "Health check endpoint called"
    )

    return {
        "status": "healthy",
        "service": "multi-agent-rag",
        "version": "1.0.0"
    }


@app.get("/protected")
async def protected_route(
    current_user=Depends(
        get_current_user
    )
):
    return {
        "message":
        "Protected route accessed successfully",
        "user": current_user
    }