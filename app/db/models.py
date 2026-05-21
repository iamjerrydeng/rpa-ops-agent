"""SQLAlchemy ORM models."""

from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    CheckConstraint,
    Index,
)
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    """Base class for all ORM models."""
    pass


class BotRun(Base):
    __tablename__ = "bot_runs"

    id = Column(Integer, primary_key=True)
    bot_name = Column(String(200), nullable=False)
    machine_name = Column(String(200), nullable=False)
    status = Column(String(20), nullable=False)
    environment = Column(String(10), nullable=False)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True))
    error_message = Column(Text)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    incidents = relationship("Incident", back_populates="related_bot_run")

    __table_args__ = (
        CheckConstraint("status IN ('Succeeded','Failed','Running','Queued')"),
        CheckConstraint("environment IN ('Prod','NonProd','Dev')"),
        Index("idx_bot_runs_composite", "environment", "status", "start_time"),
    )

    def __repr__(self) -> str:
        return f"<BotRun id={self.id} bot={self.bot_name} status={self.status}>"


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True)
    title = Column(String(400), nullable=False)
    severity = Column(String(5), nullable=False)
    status = Column(String(20), default="Open")
    description = Column(Text, nullable=False)
    assigned_to = Column(String(200), default="CoE Team")
    related_bot_run_id = Column(Integer, ForeignKey("bot_runs.id", ondelete="SET NULL"))
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    related_bot_run = relationship("BotRun", back_populates="incidents")

    __table_args__ = (
        CheckConstraint("severity IN ('P1','P2','P3','P4')"),
        CheckConstraint("status IN ('Open','In Progress','Resolved','Closed')"),
    )

    def __repr__(self) -> str:
        return f"<Incident id={self.id} severity={self.severity} title={self.title[:40]}>"


class VMStatus(Base):
    __tablename__ = "vm_status"

    id = Column(Integer, primary_key=True)
    vm_name = Column(String(200), unique=True, nullable=False)
    region = Column(String(10), nullable=False)
    status = Column(String(20), nullable=False)
    cpu_usage = Column(Numeric(5, 2))
    memory_usage = Column(Numeric(5, 2))
    pad_version = Column(String(50))
    last_heartbeat = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        CheckConstraint("region IN ('East','West')"),
        CheckConstraint("status IN ('Online','Offline','Maintenance')"),
    )

    def __repr__(self) -> str:
        return f"<VMStatus vm={self.vm_name} status={self.status}>"


class Runbook(Base):
    __tablename__ = "runbooks"

    id = Column(Integer, primary_key=True)
    title = Column(String(400), nullable=False)
    category = Column(String(30), nullable=False)
    content = Column(Text, nullable=False)
    last_reviewed = Column(DateTime)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        CheckConstraint("category IN ('Connectivity','PAD Upgrade','Bot Failure','VM Issue')"),
    )

    def __repr__(self) -> str:
        return f"<Runbook id={self.id} title={self.title[:40]}>"


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    recipient = Column(String(200), nullable=False)
    subject = Column(String(400), nullable=False)
    message = Column(Text, nullable=False)
    priority = Column(String(10), default="Normal")
    sent_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        CheckConstraint("priority IN ('High','Normal','Low')"),
    )

    def __repr__(self) -> str:
        return f"<Notification id={self.id} to={self.recipient}>"
