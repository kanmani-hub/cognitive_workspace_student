"""Agent API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Agents API placeholder")
def agents_placeholder() -> dict[str, str]:
    """Confirm the agents route group is registered."""
    return {"message": "Agents API placeholder"}
