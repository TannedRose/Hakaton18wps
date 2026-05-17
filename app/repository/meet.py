from app.db.models import Meeting, MeetingMember
from app.db.session import LocalSession
from app.schemas.meet import MeetingSchema, JoinToMeetingSchema
from app.schemas.profile import ProfileUpdateSchema
from app.validators.time import ensure_msk


async def add_meet(data: MeetingSchema) -> Meeting:
     async with LocalSession() as session:
        time_msk = await ensure_msk(data.ends_at)
        stmt = (
            Meeting(title = data.title,
                    description = data.description,
                    ends_at = time_msk,
                    created_by=data.created_by
            )
        )
        session.add(stmt)
        await session.commit()
        await session.refresh(stmt)
        return stmt

async def add_member(meet_data: JoinToMeetingSchema, prof_data: ProfileUpdateSchema) -> MeetingMember:
     async with LocalSession() as session:
        stmt = (
            MeetingMember(meeting_id = meet_data.id,
                    profile_id = prof_data.id
            )
        )
        session.add(stmt)
        await session.commit()
        await session.refresh(stmt)
        return stmt