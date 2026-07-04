"""Module F: parent & teacher summary endpoints. Logic in STEP 3."""
from fastapi import APIRouter

router = APIRouter(prefix="/api/portal", tags=["portal"])


@router.get("/health")
def health():
    return {"module": "portal", "status": "stub — implemented in STEP 3"}
