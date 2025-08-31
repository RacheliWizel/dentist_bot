from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("MODEL", "gpt-4o-mini")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "300"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.4"))

#optional SSL settings
SSL_CERT_FILE = os.getenv("SSL_CERT_FILE")
REQUESTS_CA_BUNDLE = os.getenv("REQUESTS_CA_BUNDLE")

def validate():
    if not OPENAI_API_KEY:
        raise RuntimeError("Missing OPENAI_API_KEY in environment")
