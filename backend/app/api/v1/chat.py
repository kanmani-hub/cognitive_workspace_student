"""Chat API placeholder routes."""

from fastapi import APIRouter


router = APIRouter()


@router.get("/", summary="Chat API placeholder")
def chat_placeholder() -> dict[str, str]:
    """Confirm the chat route group is registered."""
    return {"message": "Chat API placeholder"}
