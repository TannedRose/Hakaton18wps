from db.models import Meeting
from app.db.session import LocalSession

async def add_meet(data) -> Meeting:
     async with LocalSession() as session:
        stmt = (
            Meeting(title = data.title,
                    description = data.description,
                    starts_at = data.starts_at,
                    ends_at = data.ends_at,
                    created_by = data.created_by
            )
        )
        session.add(stmt)
        await session.commit()
        await session.refresh(stmt)
        return stmt