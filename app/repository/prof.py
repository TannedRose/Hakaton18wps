from app.db.models import Profile
from app.db.session import LocalSession

async def add_profile(data) -> Profile:
     async with LocalSession() as session:
        stmt = (
            Profile(user_id = data.user_id,
                    title = data.title,
                    description = data.description,
                    tags = data.tags
            )
        )
        session.add(stmt)
        await session.commit()
        await session.refresh(stmt)
        return stmt