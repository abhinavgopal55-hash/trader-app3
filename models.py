from datetime import date, datetime

from sqlalchemy import Date, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Trader(Base):
    __tablename__ = "traders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    trader_code: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)
    business_name: Mapped[str] = mapped_column(String(200), nullable=False)
    owner_name: Mapped[str] = mapped_column(String(200), nullable=False)
    mobile: Mapped[str] = mapped_column(String(30), default="", nullable=False)
    ward_no: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    building_no: Mapped[str] = mapped_column(String(50), default="", nullable=False)
    address: Mapped[str] = mapped_column(Text, default="", nullable=False)
    trade_type: Mapped[str] = mapped_column(String(200), default="", nullable=False)
    has_licence: Mapped[str] = mapped_column(String(30), nullable=False)
    licence_number: Mapped[str] = mapped_column(String(100), default="", nullable=False)
    licence_issue_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    licence_expiry_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    no_licence_reason: Mapped[str] = mapped_column(String(100), default="", nullable=False)
    remarks: Mapped[str] = mapped_column(Text, default="", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
