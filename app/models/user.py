"""Users, roles, student profiles and parent/teacher links."""
from __future__ import annotations

import enum
from datetime import datetime

from sqlalchemy import JSON, DateTime, Enum, ForeignKey, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base


class UserRole(str, enum.Enum):
    STUDENT = "student"
    PARENT = "parent"
    TEACHER = "teacher"


class Tier(str, enum.Enum):
    """Performance tiers assigned by the categorization engine."""
    VERY_BAD = "very_bad"    # 0-34%   crimson  - intensive foundations
    BAD = "bad"              # 35-54%  orange   - heavy core reinforcement
    GOOD = "good"            # 55-74%  blue     - steady optimization
    VERY_GOOD = "very_good"  # 75-100% emerald  - advanced speed & mocks


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.STUDENT)
    district: Mapped[str | None] = mapped_column(String(60))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    student_profile: Mapped["StudentProfile | None"] = relationship(
        back_populates="user", uselist=False, cascade="all, delete-orphan"
    )


class StudentProfile(Base):
    """Academic context captured during the onboarding wizard."""
    __tablename__ = "student_profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), unique=True
    )
    stream_id: Mapped[int | None] = mapped_column(ForeignKey("streams.id"))

    # Historical context: flexible JSON keeps the wizard schema-free.
    # e.g. {"O/L Mathematics": "A", "O/L Science": "B"}
    ol_results: Mapped[dict | None] = mapped_column(JSON)
    # e.g. [{"term": "2026 T1", "subject": "Physics", "marks": 62}]
    term_test_marks: Mapped[list | None] = mapped_column(JSON)

    current_tier: Mapped[Tier | None] = mapped_column(Enum(Tier))
    onboarding_complete: Mapped[bool] = mapped_column(default=False)
    baseline_complete: Mapped[bool] = mapped_column(default=False)

    # Share code parents/teachers use to link to this student
    link_code: Mapped[str] = mapped_column(String(12), unique=True, index=True)

    user: Mapped[User] = relationship(back_populates="student_profile")
    stream = relationship("Stream")
    subjects = relationship("StudentSubject", cascade="all, delete-orphan")
    availability = relationship("AvailabilitySlot", cascade="all, delete-orphan")


class StakeholderLink(Base):
    """Connects a parent or teacher account to a student account."""
    __tablename__ = "stakeholder_links"
    __table_args__ = (
        UniqueConstraint("stakeholder_id", "student_id", name="uq_stakeholder_student"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    stakeholder_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    relation: Mapped[str] = mapped_column(String(20))  # "parent" | "teacher"
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
