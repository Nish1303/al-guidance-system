"""Core Pydantic schemas. Router-specific schemas expand in STEP 3."""
from __future__ import annotations

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from ..models import BlockStatus, QuestionKind, SlotType, Tier, UserRole


# ---------- Auth ----------
class RegisterRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: UserRole = UserRole.STUDENT
    district: str | None = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole
    onboarding_complete: bool = False
    baseline_complete: bool = False


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    full_name: str
    email: EmailStr
    role: UserRole
    district: str | None


# ---------- Onboarding ----------
class AvailabilitySlotIn(BaseModel):
    day_of_week: int = Field(ge=0, le=6)
    start_hour: int = Field(ge=0, le=23)
    end_hour: int = Field(ge=1, le=24)
    slot_type: SlotType


class OnboardingRequest(BaseModel):
    stream_id: int
    subject_ids: list[int] = Field(min_length=1, max_length=4)
    ol_results: dict[str, str] | None = None
    term_test_marks: list[dict] | None = None
    availability: list[AvailabilitySlotIn]


class StreamOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    code: str
    icon: str | None
    description: str | None


class SubjectOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    is_compulsory: bool


# ---------- Assessments ----------
class QuestionOut(BaseModel):
    """Never includes correct_index — grading happens server-side only."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    text: str
    options: list[str]
    topic: str | None
    subject_id: int


class AnswerIn(BaseModel):
    question_id: int
    selected_index: int | None = None  # None = skipped
    time_taken_seconds: int | None = None


class AttemptSubmit(BaseModel):
    attempt_id: int
    answers: list[AnswerIn]
    duration_seconds: int | None = None


class TierResult(BaseModel):
    score_pct: float
    correct: int
    total: int
    tier: Tier
    tier_label: str       # "Very Bad" / "Bad" / "Good" / "Very Good"
    badge_color: str      # "crimson" / "orange" / "blue" / "emerald"
    guidance: str


# ---------- Schedule ----------
class ScheduleBlockOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    block_date: date
    start_hour: int
    end_hour: int
    subject_id: int
    topic: str | None
    status: BlockStatus
    note_id: int | None


# ---------- Focus telemetry ----------
class FocusSessionIn(BaseModel):
    schedule_block_id: int | None = None
    session_start: datetime
    session_end: datetime
    focused_seconds: int = 0
    distracted_seconds: int = 0
    away_seconds: int = 0
    phone_detections: int = 0
    fatigue_events: int = 0


class WeeklyRankOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    week_start: date
    avg_quiz_pct: float
    avg_focus_pct: float
    goal_completion_pct: float
    composite_score: float
    tier_before: Tier | None
    tier_after: Tier | None
    promoted: bool
