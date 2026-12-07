"""Document API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Documents API placeholder")
def documents_placeholder() -> dict[str, str]:
    """Confirm the documents route group is registered."""
    return {"message": "Documents API placeholder"}
