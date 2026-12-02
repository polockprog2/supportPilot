from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "healthy",
            "message": "SupportPilot is running smoothly!"
            }