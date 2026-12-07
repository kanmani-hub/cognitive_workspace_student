"""User API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Users API placeholder")
def users_placeholder() -> dict[str, str]:
    """Confirm the users route group is registered."""
    return {"message": "Users API placeholder"}
