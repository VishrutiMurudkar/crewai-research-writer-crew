import html
import os
import re

text = open("article.md", encoding="utf-8").read()

safe = html.escape(text)
safe = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", safe)
safe = re.sub(
    r"(https?://[^\s)\]<]*[^\s)\].,;<])",
    r'<a href="\1" target="_blank">\1</a>',
    safe,
)
safe = safe.replace("\n", "<br>\n")

page = (
    "<html><head><meta charset='utf-8'></head>"
    "<body style='font-family:Segoe UI,Arial;max-width:700px;"
    "margin:30px auto;line-height:1.6'>" + safe + "</body></html>"
)

open("article.html", "w", encoding="utf-8").write(page)
os.startfile("article.html")