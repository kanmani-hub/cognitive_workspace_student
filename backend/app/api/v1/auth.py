"""Authentication API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Authentication API placeholder")
def auth_placeholder() -> dict[str, str]:
    """Confirm the authentication route group is registered."""
    return {"message": "Authentication API placeholder"}
