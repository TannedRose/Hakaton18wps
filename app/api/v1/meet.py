from fastapi import APIRouter
from services.meet import new_meet
from db.models import Meeting

router = APIRouter()

@router.post("/meeting")
async def meeting(data: Meeting):
    return await new_meet(data)