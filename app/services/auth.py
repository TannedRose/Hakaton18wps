from app.schemas.auth import Registration

from app.repository.auth import is_user_exists


async def registration(data: Registration):
    await add_user(data)
