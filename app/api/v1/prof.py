from fastapi import APIRouter
from services.prof import new_profile
from db.models import Profile

router = APIRouter()

@router.post("/profile")
async def profile(data: Profile):
    return await new_profile(data)