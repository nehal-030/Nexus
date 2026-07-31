from fastapi import APIRouter

router = APIRouter()


@router.get("/", tags=["Root"])
def root():
    return {
        "status": "running",
        "message": "Welcome to Nexus API 🚀"
    }