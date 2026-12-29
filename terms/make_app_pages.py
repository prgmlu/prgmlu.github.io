#!/usr/bin/env python3
"""Write terms/<slug>/index.html for each app from the shared terms/index.html.

Google Play asks for a Terms of Service URL that applies specifically to each app,
so every app gets a copy of the shared terms that names it. Edit terms/index.html,
then run: python3 terms/make_app_pages.py
"""
from html import escape
from pathlib import Path

APPS = [  # (slug, Play title, package); slugs match the <slug>-privacy repos
    ("arabic-writing-journey", "Arabic Alphabet: Write & Learn", "com.cfe.arabicwritingjourney"),
    ("chess-endgame-studies", "Chess Tactics: Endgame Studies", "com.cfe.endgamestudies"),
    ("feet-inch-calculator", "Feet Inch Fraction Calculator", "com.cfe.feetinchcalculator"),
    ("star-map", "Stargazer", "com.cfe.starmap"),
    ("voice-changer", "Reverse Audio + Voice Changer", "com.cfe.voicechanger"),
    ("euchre", "Euchre Offline: Classic & Fair", "com.cfe.euchre"),
    ("cryptogram", "Cryptogram", "com.cfe.cryptogram"),
    ("solitaire", "Klondike", "com.cfe.solitaire"),
    ("gomoku", "Gomoku", "com.cfe.gomoku"),
    ("dots-and-boxes", "Dots and Boxes", "com.cfe.dotsandboxes"),
    ("go-game", "Go Game", "com.cfe.gogame"),
    ("love-counter", "Love Counter", "com.cfe.lovecounter"),
    ("simulado-cnh", "Simulado Prova CNH 2027", "com.cfe.simuladocnh"),
]

HERE = Path(__file__).parent
shared = (HERE / "index.html").read_text()
INTRO = "<p>These terms apply to every app published on Google Play under the developer name"
TITLE = "<title>Terms of Service · Koala Chess Studio</title>"
H1 = "<h1>Terms of Service</h1>"

for slug, title, package in APPS:
    name = escape(title)
    page = shared
    for old, new in [
        (TITLE, f"<title>Terms of Service · {name}</title>"),
        (H1, f"<h1>{name}: Terms of Service</h1>"),
        (INTRO, f"<p>These terms apply to the Android app <strong>{name}</strong> (Google Play package <code>{package}</code>), published on Google Play under the developer name"),
        ("By installing or using one of our apps, you agree", "By installing or using the app, you agree"),
    ]:
        assert page.count(old) == 1, f"{slug}: expected one '{old}'"
        page = page.replace(old, new)
    out = HERE / slug / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page)
    print(f"https://prgmlu.github.io/terms/{slug}/")
