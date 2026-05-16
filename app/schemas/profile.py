from pydantic import BaseModel


class ProfileSchema(BaseModel):
    title: str
    description: str
    tags: