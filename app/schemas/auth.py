from pydantic import BaseModel, field_validator

from app.repository.auth import is_user_exists


class Registration(BaseModel):
    login: str
    password: str

    @field_validator("login")
    async def login_validator(self, login):
        login = login.strip()
        if len(login) < 6 or len(login) > 30:
            raise ValueError("Invalid login")
        if await is_user_exists(login):
            raise ValueError("Account already exists")
        return login

    @field_validator("password")
    async def password_validator(self, password):
        password = password.strip()
        if len(password) < 5 or len(password) > 30:
            raise ValueError("Invalid password")
        return password
