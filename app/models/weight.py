from __future__ import annotations
from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Integer, DateTime, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.db import Base

if TYPE_CHECKING:
    from .member import MemberORM

class WeightORM(Base):
    __tablename__ = "weights"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    weight: Mapped[float] = mapped_column(Float, nullable=False)
    measured_on: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    member_id: Mapped[int] = mapped_column(ForeignKey("members.id"), index=True)
    member: Mapped["MemberORM"] = relationship(back_populates="weights")
