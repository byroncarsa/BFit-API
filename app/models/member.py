from __future__ import annotations
from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.db import Base

if TYPE_CHECKING:
    from .user import UserORM
    from .weight import WeightORM
    from .measurement import MeasurementORM
    from .progress_photo import ProgressPhotoORM

class MemberORM(Base):
    __tablename__ = "members"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=True)
    birth_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    height: Mapped[float] = mapped_column(Float, nullable=True)
    target_weight: Mapped[float] = mapped_column(Float, nullable=False)
    
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    user: Mapped["UserORM"] = relationship(back_populates="members")
    weights: Mapped[list["WeightORM"]] = relationship(back_populates="member")
    measurements: Mapped[list["MeasurementORM"]] = relationship(back_populates="member")
    progress_photos: Mapped[list["ProgressPhotoORM"]] = relationship(back_populates="member")
    