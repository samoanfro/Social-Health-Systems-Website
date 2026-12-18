#!/usr/bin/env python3
"""Guard the Vā launch page against retired copy and missing sections."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".html", ".css", ".js", ".json", ".md", ".xml", ".txt", ".svg"}
SKIP_DIRS = {".git"}

BANNED = [
    "social health initiative",
    "learnworlds",
    "pokémon",
    "pokemon",
    "tautai",
    "social layer",
    "social health curriculum",
    "social health certified",
    "12 million",
    "12m download",
    "part-time",
    "part time",
    "herriman",
    "nonprofit",
    "non-profit",
    "donation",
    "text-transform",
    "foundingdate",
]

REQUIRED = [
    "We help companies get better at being human together.",
    "Book a Free 30-Minute Discovery Call",
    "Book a Free Discovery Call",
    "What Vā Is",
    "Five Foundations",
    "Connection Before Concern",
    "Statements Before Questions",
    "Permission to Come Aboard",
    "The Control Flip",
    "Social Cardio",
    "Relational and Emotional Safety + Fluency",
    "RESF",
    "Connection Currency",
    "Crew",
    "Voyager",
    "Navigator",
    "Wayfinder",
    "Master Wayfinder",
    "Invitation Only",
    "Free 30-Minute Discovery Call",
    "Live Crew Pilot",
    "License Wayfinder Facilitators",
    "Where Vā Works",
    "David Kozlowski, LMFT",
    "CEO",
    "Fred Siaosi",
    "Larry Tietjen",
    "Tanya Hallman",
    "Chief Operations & Strategy Officer",
    "Chief Revenue Officer",
    "VP of Marketing and Sales",
    "behavioral layer",
    "Polynesian",
    "Connection creates innovation",
    "living thing that must be actively maintained",
    "Respect and humility",
    "Reciprocity and duty",
    "Harmony and balance",
    "When relationships go untended",
    "When the Vā is actively tended and repaired",
    "real danger and harm",
    "active repair and reconciliation",
    "SHS_BOOKING_WEBHOOK_URL",
    "VITE_BOOKING_WEBHOOK_URL",
    "NEXT_PUBLIC_BOOKING_WEBHOOK_URL",
    "Plus Jakarta Sans",
    "family=Inter",
]

ASSETS = [
    "assets/settled-badge.png",
    "assets/va-navy-square.svg",
    "assets/va-navy-square-32.png",
    "assets/va-navy-square-180.png",
    "assets/va-navy-circle-512.png",
    "assets/brand-tokens.css",
    "assets/brand-tokens.json",
    "assets/booking-config.js",
    "assets/site.js",
]


def files():
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name == "check_launch.py":
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            yield path


def main() -> int:
    errors = []
    blob_parts = []
    for path in files():
        text = html.unescape(path.read_text(encoding="utf-8"))
        if "\ufffd" in text:
            errors.append(f"{path.relative_to(ROOT)} has a replacement character")
        relative = str(path.relative_to(ROOT))
        lowered = text.lower()
        for phrase in BANNED:
            if phrase in lowered:
                errors.append(f"{relative} contains {phrase!r}")
        if re.search(r"\b2010\b|\b2011\b", text):
            errors.append(f"{relative} contains a retired year")
        if re.search(r"VĀ", text):
            errors.append(f"{relative} contains VĀ")
        if re.search(r"(?<![A-Za-z])VA(?![A-Za-z])", text):
            errors.append(f"{relative} contains VA as a standalone brand")
        if re.search(r"(?<![A-Za-z])Va(?!ā)", text):
            errors.append(f"{relative} contains Va without the macron")
        if re.search(r"\$\s?\d", text):
            errors.append(f"{relative} contains a dollar amount")
        if "shi" in lowered and re.search(r"(?<![A-Za-z])SHi(?![A-Za-z])", text):
            errors.append(f"{relative} contains SHi")
        blob_parts.append(text)

    blob = "\n".join(blob_parts)
    if "ā" not in blob and "&#257;" not in blob and "\\u0101" not in blob:
        errors.append("Vā macron is missing from the site text")
    for phrase in REQUIRED:
        if phrase not in blob:
            errors.append(f"missing required copy: {phrase}")
    for asset in ASSETS:
        if not (ROOT / asset).is_file():
            errors.append(f"missing asset: {asset}")

    index = (ROOT / "index.html").read_text(encoding="utf-8")
    for needle in ("rel=\"icon\"", "rel=\"apple-touch-icon\"", "og:image", "charset=\"UTF-8\""):
        if needle not in index:
            errors.append(f"index.html missing {needle}")

    if errors:
        print("\n".join(errors))
        return 1
    print("launch check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
