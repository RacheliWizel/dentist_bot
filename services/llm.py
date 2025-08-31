from openai import OpenAI
import httpx, certifi, os
from pathlib import Path
import config


_http_client = httpx.Client(verify=certifi.where())

_client = OpenAI(
    api_key=config.OPENAI_API_KEY,
    http_client=_http_client
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SYSTEM_PROMPT_PATH = PROJECT_ROOT / "prompts" / "system_prompt.txt"
_SYSTEM_PROMPT = SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")

def ask_llm(message: str) -> str:
    """send message to LLM and return response text"""
    resp = _client.chat.completions.create(
        model=config.MODEL,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": message.strip()}
        ],
        max_tokens=config.MAX_TOKENS,
        temperature=config.TEMPERATURE,
    )
    return resp.choices[0].message.content.strip()
