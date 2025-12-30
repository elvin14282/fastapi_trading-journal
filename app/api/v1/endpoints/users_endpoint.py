from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["User"]
)

@router.get("/")
def first_function():
    return "first_function"