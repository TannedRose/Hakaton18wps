# from decimal import Decimal
#
# from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
#
#
# class Base(DeclarativeBase):
#     pass
#
#
# class User(Base):
#     __tablename__ = "wallet"
#
#     id: Mapped[int] = mapped_column(primary_key=True)
#     nickname: Mapped[str]
#     telegram: Mapped[str]
#     email: Mapped[str]
#     phone: Mapped[str]
#
# class Meet(Base):
#     __tablename__ = "meet"
#
#     id: Mapped[int] = mapped_column(primary_key=True)
#     admin: