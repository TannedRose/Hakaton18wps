from fastapi import APIRouter, Depends
from app.services.meet import new_meet, new_meet_member
from app.schemas.meet import MeetingSchema, JoinToMeetingSchema
from app.schemas.profile import ProfileUpdateSchema
from app.validators.password import get_current_user

router = APIRouter()

@router.post("/meeting")
async def meeting(data: MeetingSchema,
                  current_user: dict = Depends(get_current_user)):
    """Создание встречи"""
    return await new_meet(data, current_user)

@router.post("/meeting/join_user")
async def join_user(meet_data: JoinToMeetingSchema,
                  prof_data: ProfileUpdateSchema):
    """Добавление участника встречи встречи"""
    return await new_meet_member(meet_data, prof_data)
    