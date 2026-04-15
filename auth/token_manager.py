import httpx
import time
from config import CLIENT_ID, CLIENT_SECRET, BASE_URL

_token: str | None = None
_token_expiry: float = 0


def get_token() -> str:
    global _token, _token_expiry

    # Return cached token if still valid (with 30s safety buffer)
    if _token and time.time() < _token_expiry - 30:
        return _token

    response = httpx.post(
        f"{BASE_URL}/oauth/token",
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    response.raise_for_status()

    data = response.json()
    _token = data["access_token"]
    _token_expiry = time.time() + data["expires_in"]

    return _token
