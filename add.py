from openai import OpenAI
import httpx, certifi
from dotenv import load_dotenv
import os

load_dotenv()

# להשתמש ב־CA bundle המעודכן של certifi
http_client = httpx.Client(verify=certifi.where())

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    http_client=http_client
)

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "אתה עוזר במרפאת שיניים."},
        {"role": "user", "content": "שלום!"}
    ]
)
print(resp.choices[0].message.content)
