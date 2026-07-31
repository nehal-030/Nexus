from fastapi import APIRouter

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


@router.get("/")
def projects():
    return {"module": "Projects"}