from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def healthCheck():
    return {"service": "data-agent",
            "status": "healthy"
            }