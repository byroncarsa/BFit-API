from __future__ import annotations
from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.db import Base

if TYPE_CHECKING:
    from .member import MemberORM


class ProgressPhotoORM(Base):
    __tablename__ = "progress_photos"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    storage_key: Mapped[str] = mapped_column(String(100), nullable=False)
    taken_on: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    pose: Mapped[str] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    
    member_id: Mapped[int] = mapped_column(ForeignKey("members.id"), index=True)
    member: Mapped["MemberORM"] = relationship(back_populates="progress_photos")