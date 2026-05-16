from fastapi import Depends

from app.repository.auth import get_user_by_login
from app.repository.meet import add_meet
from app.schemas.meet import MeetingSchema
from app.validators.password import get_current_user


async def new_meet(data: MeetingSchema, current_user: dict = Depends(get_current_user)):
    user = await get_user_by_login(current_user['login'])
    meet = await add_meet(data, user.id)
    if meet is not None:
        return {"id": data.id, "name": data.title}
    else:
        return {"ok": False}