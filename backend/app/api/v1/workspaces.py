"""Workspace API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Workspaces API placeholder")
def workspaces_placeholder() -> dict[str, str]:
    """Confirm the workspaces route group is registered."""
    return {"message": "Workspaces API placeholder"}
