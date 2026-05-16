from fastapi import APIRouter
from app.services.meet import new_meet
from app.schemas.meet import Meeting

router = APIRouter()

@router.post("/meeting")
async def meeting(data: Meeting):
    return await new_meet(data)