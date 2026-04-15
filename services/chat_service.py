import httpx
from config import BASE_URL, PRODUCT_ID, TIMEOUT
from auth.token_manager import get_token


def start_chat() -> dict:
    token = get_token()

    response = httpx.post(
        f"{BASE_URL}/chat/new",
        headers={"Authorization": f"Bearer {token}"},
        json={"product_id": PRODUCT_ID},
        timeout=TIMEOUT,
    )
    response.raise_for_status()

    return response.json()


def get_history(chat_id: str) -> dict:
    token = get_token()

    response = httpx.get(
        f"{BASE_URL}/chat/{chat_id}/history",
        headers={"Authorization": f"Bearer {token}"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()

    return response.json()


def send_message(chat_id: str, message: str, language: str = "en-US") -> dict:
    token = get_token()

    response = httpx.post(
        f"{BASE_URL}/chat/query",
        headers={"Authorization": f"Bearer {token}"},
        params={
            "chat_id": chat_id,
            "message": message,
            "language_culture_code": language,
        },
        timeout=TIMEOUT,
    )
    response.raise_for_status()

    return response.json()
