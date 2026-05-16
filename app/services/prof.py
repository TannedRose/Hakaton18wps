from app.repository.prof import add_profile
from app.db.models import Profile

async def new_profile(data: Profile):
    prof = await add_profile(data)
    if prof is not None:
        return {"id": data.id, "name": data.title}
    else:
        return {"ok": False}