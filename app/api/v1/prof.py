from fastapi import APIRouter
from app.services.prof import new_profile
from app.db.models import Profile

router = APIRouter()

@router.post("/profile")
async def profile(data: str):
    return await new_profile(data)