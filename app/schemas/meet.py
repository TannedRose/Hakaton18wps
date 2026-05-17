from datetime import datetime

from pydantic import BaseModel


class MeetingSchema(BaseModel):
    title: str
    description: str
    ends_at: datetime
