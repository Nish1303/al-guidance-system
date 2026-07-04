"""Import every model so Base.metadata.create_all registers all tables."""
from .user import User, UserRole, Tier, StudentProfile, StakeholderLink
from .academic import Stream, Subject, StudentSubject, Question, QuestionKind, ShortNote
from .assessment import AssessmentAttempt, AttemptAnswer
from .tracking import (
    AvailabilitySlot, SlotType,
    ScheduleBlock, BlockStatus,
    FocusLog, WeeklyRank,
)

__all__ = [
    "User", "UserRole", "Tier", "StudentProfile", "StakeholderLink",
    "Stream", "Subject", "StudentSubject", "Question", "QuestionKind", "ShortNote",
    "AssessmentAttempt", "AttemptAnswer",
    "AvailabilitySlot", "SlotType", "ScheduleBlock", "BlockStatus",
    "FocusLog", "WeeklyRank",
]
