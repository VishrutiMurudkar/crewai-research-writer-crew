import re
import httpx

text = open("article.md", encoding="utf-8").read()
links = re.findall(r"https?://[^\s)\]>\"]+", text)
links = sorted(set(l.rstrip(".,;") for l in links))

if not links:
    print("No links found in article.md")

for url in links:
    try:
        r = httpx.get(
            url,
            follow_redirects=True,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        print(r.status_code, url)
    except Exception:
        print("ERROR", url)