from fastapi import APIRouter

router = APIRouter(
    prefix="/goals",
    tags=["Goals"]
)


@router.get("/")
def goals():
    return {"module": "Goals"}