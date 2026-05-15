from fastapi import APIRouter
# from app.schemas import OperationRequest

router = APIRouter()


# @router.get("/login", tags=["login"])
# async def login():


@router.get("/health")
async def health():
    return {"status": "ok"}