
from fastapi import FastAPI
from app.api.routes import chat, health

app = FastAPI(
    title="SupportPilot API",
    description="AI-powered customer support platform",
    version="0.1.0",
)

# Register routers
app.include_router(health.router)

app.include_router(
    chat.router,
    prefix="/api/v1",
    tags=["Chat"]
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
