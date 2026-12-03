from fastapi import FastAPI
from app.api.routes import chat, health, businesses
from app.config import settings
    

app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
)

# Register routers
app.include_router(health.router)

app.include_router(
    chat.router,
    prefix="/api/v1",
    tags=["Chat"]
)

app.include_router(
    businesses.router,
    prefix="/api/v1",
    tags=["Businesses"],
)


@app.get("/api/v1/status")
def get_status():
    return {
        "project": "SupportPilot",
        "status": "under development"
    }


@app.get("/api/v1/info")
def get_info():
    return {
        "name": "SupportPilot",
        "purpose": "AI-powered customer support",
        "version": "0.1.0"
    }
