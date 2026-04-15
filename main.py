import uvicorn
from fastapi import FastAPI
from routes.chat_routes import router
from config import HOST, PORT

app = FastAPI(
    title="EG Assistant Microservice",
    description=(
        "Python microservice that bridges **Sigma Estimates (Delphi)** with the **EG Assistant AI API**.\n\n"
        "## How to use\n"
        "1. Call `POST /chat/start` to create a new chat session — note the chat ID from the response.\n"
        "2. Call `POST /chat/message` with that chat ID and your message to get an AI reply.\n"
        "3. Repeat step 2 for each message in the conversation.\n\n"
        "## Notes\n"
        "- All credentials (CLIENT_ID, CLIENT_SECRET, PRODUCT_ID) must be set in the `.env` file before starting.\n"
        "- Responses are passed through directly from EG Assistant — field names reflect their API."
    ),
    version="1.0.0",
)

app.include_router(router)


@app.get("/health", summary="Health Check", tags=["Status"])
def health():
    """Check if the microservice is running. No credentials required."""
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host=HOST, port=PORT, reload=True)
