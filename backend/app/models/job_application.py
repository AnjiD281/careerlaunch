from datetime import date, datetime

from sqlalchemy import Date, DateTime, Integer, String, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base

class JobApplication(Base):
    __tablename__ = "job_applications"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key= True,
        index=True,
    )

    user_id : Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    company_name : Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    job_title: Mapped[str] = mapped_column(
    String(150),
    nullable=False
)

    status : Mapped[str] = mapped_column(
        String(150),
        default="Applied",
        nullable=False
    )

    job_type : Mapped[str|None] = mapped_column(
        String(150),
        nullable=True
    )

    location: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    job_url : Mapped[str|None] = mapped_column(
        String(500),
        nullable=True
    )

    applied_date : Mapped[date] = mapped_column(
        Date,
        default=date.today,
        nullable=False
    )

    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )