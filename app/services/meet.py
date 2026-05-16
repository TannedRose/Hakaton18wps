from app.repository.meet import add_meet
from app.db.models import Meeting

async def new_meet(data: Meeting):
    meet = await add_meet(data)
    if meet is not None:
        return {"id": data.id, "name": data.title}
    else:
        return {"ok": False}