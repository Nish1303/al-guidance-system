"""Module C: adaptive schedule generation + short notes. Logic in STEP 3."""
from fastapi import APIRouter

router = APIRouter(prefix="/api/schedule", tags=["schedule"])


@router.get("/health")
def health():
    return {"module": "schedule", "status": "stub — implemented in STEP 3"}
