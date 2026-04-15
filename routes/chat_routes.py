from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.chat_service import start_chat, send_message, get_history

router = APIRouter()


class MessageRequest(BaseModel):
    chat_id: str
    message: str
    language: str = "en-US"


@router.post(
    "/chat/start",
    summary="Start a New Chat Session",
    tags=["Chat"],
)
def start_chat_session():
    """
    Creates a new chat session with EG Assistant.

    **Step 1 — call this first before sending any messages.**

    Returns the full JSON response from EG Assistant.
    Copy the chat ID field from the response and use it in `/chat/message`.

    Requires `PRODUCT_ID` to be set in `.env`.
    """
    try:
        return start_chat()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/chat/{chat_id}/history",
    summary="Get Chat History",
    tags=["Chat"],
)
def get_chat_history(chat_id: str):
    """
    Retrieves the full message history for an existing chat session.

    - `chat_id`: the ID returned from `/chat/start`

    Returns all messages exchanged in the session from EG Assistant.
    Useful for restoring a conversation when the user reopens the chat window.
    """
    try:
        return get_history(chat_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/chat/message",
    summary="Send a Message",
    tags=["Chat"],
)
def send_chat_message(request: MessageRequest):
    """
    Sends a message to an existing chat session and returns the AI reply.

    **Step 2 — repeat this for every message in the conversation.**

    - `chat_id`: the ID returned from `/chat/start`
    - `message`: your question or message (max 520 characters)
    - `language`: language code, default is `en-US`

    Returns the full JSON response from EG Assistant.
    """
    try:
        return send_message(request.chat_id, request.message, request.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
