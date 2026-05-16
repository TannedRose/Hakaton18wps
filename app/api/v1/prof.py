from fastapi import APIRouter
from app.services.prof import new_profile
from app.schemas.profile import Profile

router = APIRouter()

@router.post("/profile")
async def profile(data: str):
    return await new_profile(data)