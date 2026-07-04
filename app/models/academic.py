"""G.C.E. A/L academic domain: streams, subjects, question bank, short notes."""
from __future__ import annotations

import enum

from sqlalchemy import JSON, Enum, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base
from .user import Tier


class Stream(Base):
    """A/L streams: Physical Science, Biological Science, Commerce, Arts, Technology."""
    __tablename__ = "streams"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(60), unique=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)  # e.g. "PHY_SCI"
    icon: Mapped[str | None] = mapped_column(String(40))         # lucide icon name
    description: Mapped[str | None] = mapped_column(String(255))

    subjects: Mapped[list["Subject"]] = relationship(back_populates="stream")


class Subject(Base):
    __tablename__ = "subjects"
    __table_args__ = (UniqueConstraint("stream_id", "name", name="uq_stream_subject"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    stream_id: Mapped[int] = mapped_column(ForeignKey("streams.id"))
    name: Mapped[str] = mapped_column(String(80))
    is_compulsory: Mapped[bool] = mapped_column(default=False)

    stream: Mapped[Stream] = relationship(back_populates="subjects")


class StudentSubject(Base):
    """Subjects a student picked in the onboarding checklist (typically 3)."""
    __tablename__ = "student_subjects"
    __table_args__ = (
        UniqueConstraint("profile_id", "subject_id", name="uq_profile_subject"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(
        ForeignKey("student_profiles.id", ondelete="CASCADE")
    )
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id"))

    subject: Mapped[Subject] = relationship()


class QuestionKind(str, enum.Enum):
    BASELINE = "baseline"  # Module B common assessment
    MICRO = "micro"        # Module E 5-question pop quizzes


class Question(Base):
    """MCQ bank powering both baseline and micro assessments."""
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id"))
    kind: Mapped[QuestionKind] = mapped_column(Enum(QuestionKind))
    topic: Mapped[str | None] = mapped_column(String(120))
    difficulty: Mapped[int] = mapped_column(Integer, default=2)  # 1 easy .. 4 hard
    text: Mapped[str] = mapped_column(Text)
    options: Mapped[list] = mapped_column(JSON)          # ["A ...", "B ...", ...]
    correct_index: Mapped[int] = mapped_column(Integer)  # 0-based
    explanation: Mapped[str | None] = mapped_column(Text)

    subject: Mapped[Subject] = relationship()


class ShortNote(Base):
    """Revision content cards served on the adaptive dashboard (Module C)."""
    __tablename__ = "short_notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id"))
    topic: Mapped[str] = mapped_column(String(120))
    tier_level: Mapped[Tier] = mapped_column(Enum(Tier))  # depth targeted at a tier
    title: Mapped[str] = mapped_column(String(160))
    content_md: Mapped[str] = mapped_column(Text)         # markdown body
    key_equations: Mapped[list | None] = mapped_column(JSON)
    est_read_minutes: Mapped[int] = mapped_column(Integer, default=5)

    subject: Mapped[Subject] = relationship()
