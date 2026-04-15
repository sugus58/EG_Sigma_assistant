from dotenv import load_dotenv
import os

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
BASE_URL = os.getenv("BASE_URL", "https://api.aicoe.test.egaiassistant.com")
PRODUCT_ID = os.getenv("PRODUCT_ID")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))
TIMEOUT = int(os.getenv("TIMEOUT", "60"))
