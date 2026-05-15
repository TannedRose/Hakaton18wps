from fastapi import APIRouter
from app.schemas.auth import Registration
from app.services.auth import registration

router = APIRouter()


@router.get("/registration")
async def registration(data: Registration):
    return await registration(data)


@router.get("/health")
async def health():
    return {"status": "ok"}
