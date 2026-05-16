from datetime import datetime

from pydantic import BaseModel


class Meeting(BaseModel):
    title: str
    description: str
    ends_at: datetime