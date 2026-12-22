from __future__ import annotations
from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.db import Base

if TYPE_CHECKING:
    from .member import MemberORM


class MeasurementORM(Base):
    __tablename__ = "measurements"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    measured_on: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    chest: Mapped[float] = mapped_column(Float, nullable=False)
    waist: Mapped[float] = mapped_column(Float, nullable=False)
    hip: Mapped[float] = mapped_column(Float, nullable=False)
    left_arm: Mapped[float] = mapped_column(Float, nullable=False)
    right_arm: Mapped[float] = mapped_column(Float, nullable=False)
    left_forearm: Mapped[float] = mapped_column(Float, nullable=False)
    right_foreamr: Mapped[float] = mapped_column(Float, nullable=False)
    left_thigh: Mapped[float] = mapped_column(Float, nullable=False)
    right_thigh: Mapped[float] = mapped_column(Float, nullable=False)
    left_calf: Mapped[float] = mapped_column(Float, nullable=False)
    right_calf: Mapped[float] = mapped_column(Float, nullable=False)
    
    member_id: Mapped[int] = mapped_column(ForeignKey("members.id"), index=True)
    member: Mapped["MemberORM"] = relationship(back_populates="measurements")
    
    
    