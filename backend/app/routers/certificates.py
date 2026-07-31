from fastapi import APIRouter

router = APIRouter(
    prefix="/certificates",
    tags=["Certificates"]
)


@router.get("/")
def certificates():
    return {"module": "Certificates"}