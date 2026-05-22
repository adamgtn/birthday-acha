#!/usr/bin/env python3
"""Build standalone birthday HTML with base64-embedded images + music.

Usage:
    python3 build.py

Output: dist/happy_birthday_acha.html
"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
TEMPLATE = ROOT / "template.html"
OUTPUT = ROOT / "dist" / "happy_birthday_acha.html"

def b64(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")

html = TEMPLATE.read_text(encoding="utf-8")

# Embed 9 character images
for i in range(1, 10):
    data = b64(ASSETS / f"{i}.png")
    html = html.replace(f"{{{{IMG_{i}}}}}", f"data:image/png;base64,{data}")

# Embed MP3 background music
music_b64 = b64(ASSETS / "music.mp3")
html = html.replace("{{MUSIC_MP3}}", f"data:audio/mpeg;base64,{music_b64}")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_bytes(html.encode("utf-8"))

# Also write to root index.html for GitHub Pages clean URL
ROOT_INDEX = ROOT / "index.html"
ROOT_INDEX.write_bytes(html.encode("utf-8"))

size_mb = OUTPUT.stat().st_size / (1024 * 1024)
print(f"Built {OUTPUT} ({size_mb:.2f} MB)")
print(f"Built {ROOT_INDEX} ({size_mb:.2f} MB)")
