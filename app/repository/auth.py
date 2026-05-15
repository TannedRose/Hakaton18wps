import base64
import hashlib

from sqlalchemy import select

from app.db.models import User
from app.db.session import LocalSession
from settings import settings


async def hash_password_sha256_salt(password: str) -> dict:
    salt = settings.SALT

    # Добавляем соль к паролю (конкатенация)
    salted_password = password.encode('utf-8') + salt

    # Хэшируем SHA-256
    hash_obj = hashlib.sha256(salted_password)
    password_hash = hash_obj.digest()

    # Возвращаем соль и хеш (оба нужно хранить в БД)
    return {
        'salt': base64.b64encode(salt).decode('utf-8'),
        'hash': base64.b64encode(password_hash).decode('utf-8')
    }

async def is_user_exists(login: str) -> bool:
    async with LocalSession() as session:
        stmt = (
            select(User.id)
            .where(User.nickname == login)
            .limit(1)
        )
        result = await session.execute(stmt)
        user_id = result.scalar()

        return user_id is not None

async def add_user(data: User):
    async with LocalSession() as session:
        stmt = (
            User(
                nickname=data.nickname,
                password_hash=
            )
        )