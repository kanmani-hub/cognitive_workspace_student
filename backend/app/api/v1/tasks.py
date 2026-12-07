"""Task API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Tasks API placeholder")
def tasks_placeholder() -> dict[str, str]:
    """Confirm the tasks route group is registered."""
    return {"message": "Tasks API placeholder"}
