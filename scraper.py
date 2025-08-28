import requests
from bs4 import BeautifulSoup

url = "https://lisaer00v.enfoladyzjklcright.shop/it/football.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

partite = []
for match in soup.select(".match-item"):  # <-- cambia in base al sito
    squadra1 = match.select_one(".team1").get_text(strip=True)
    squadra2 = match.select_one(".team2").get_text(strip=True)
    orario = match.select_one(".time").get_text(strip=True)
    link = match.select_one("a")["href"]
    partite.append((squadra1, squadra2, orario, link))

html = """<!DOCTYPE html>
<html lang="it">
<head><meta charset="UTF-8"><title>Partite Calcio</title></head>
<body><h1>Partite</h1>
"""
for s1, s2, orario, link in partite:
    html += f"<div><b>{orario}</b> — {s1} vs {s2} — <a href='{link}'>Link</a></div>\n"
html += "</body></html>"

with open("partite.html", "w", encoding="utf-8") as f:
    f.write(html)

