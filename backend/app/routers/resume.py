from fastapi import APIRouter

router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)


@router.get("/")
def resume():
    return {"module": "Resume"}