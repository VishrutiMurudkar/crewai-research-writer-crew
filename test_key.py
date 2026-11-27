import os
import httpx
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

r = httpx.get(
    "https://generativelanguage.googleapis.com/v1beta/models",
    headers={"x-goog-api-key": key},
    timeout=30,
)
print("Status:", r.status_code)

if r.status_code == 200:
    names = [m["name"] for m in r.json().get("models", [])]
    print("Models found:", len(names))
    for n in [n for n in names if "flash" in n][:8]:
        print(n)
else:
    print(r.text[:300])