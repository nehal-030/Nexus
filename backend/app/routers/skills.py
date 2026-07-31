from fastapi import APIRouter

router = APIRouter(
    prefix="/skills",
    tags=["Skills"]
)


@router.get("/")
def skills():
    return {"module": "Skills"}