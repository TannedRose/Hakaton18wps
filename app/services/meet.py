from fastapi import Depends

from app.repository.auth import get_user_by_login
from app.repository.meet import add_meet, add_member
from app.schemas.meet import MeetingSchema, JoinToMeetingSchema
from app.schemas.profile import ProfileUpdateSchema
from app.validators.password import get_current_user


async def new_meet(data: MeetingSchema, current_user: dict = Depends(get_current_user)):
    meet = await add_meet(data)
    if meet is not None:
        return {"id": meet.id, "title": meet.title, "description": meet.description}
    else:
        return {"ok": False}

async def new_meet_member(meet_data: JoinToMeetingSchema, prof_data: ProfileUpdateSchema):
    member = await add_member(meet_data, prof_data)
    if member is not None:
        return {"id": member.id, "meeting_id": member.meeting_id, "profile_id": member.profile_id}
    else:
        return {"ok": False}