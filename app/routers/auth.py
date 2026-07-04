"""Authentication: register / login / me. Full JWT logic in STEP 3."""
from fastapi import APIRouter

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.get("/health")
def health():
    return {"module": "auth", "status": "stub — implemented in STEP 3"}
