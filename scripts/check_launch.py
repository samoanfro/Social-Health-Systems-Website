#!/usr/bin/env python3
"""Guard the eight-page Vā site."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".html", ".css", ".js", ".json", ".md", ".xml", ".txt", ".svg"}
SKIP_DIRS = {".git"}
PAGES = [
    "index.html",
    "what-is-va/index.html",
    "foundations/index.html",
    "certification/index.html",
    "how-we-start/index.html",
    "schools-and-healthcare/index.html",
    "about/index.html",
    "book/index.html",
]
CANONICAL = {
    "index.html": "https://socialhealthsystems.com/",
    "what-is-va/index.html": "https://socialhealthsystems.com/what-is-va/",
    "foundations/index.html": "https://socialhealthsystems.com/foundations/",
    "certification/index.html": "https://socialhealthsystems.com/certification/",
    "how-we-start/index.html": "https://socialhealthsystems.com/how-we-start/",
    "schools-and-healthcare/index.html": "https://socialhealthsystems.com/schools-and-healthcare/",
    "about/index.html": "https://socialhealthsystems.com/about/",
    "book/index.html": "https://socialhealthsystems.com/book/",
}

BANNED = [
    "social health initiative",
    "learnworlds",
    "pokémon",
    "pokemon",
    "tautai",
    "korn ferry",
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
    "Hey, would you mind if I ask you a question?",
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
    "Paid Live Crew Pilot",
    "License Internal Wayfinders",
    "Where Vā Works",
    "David Kozlowski, LMFT",
    "Chief Executive Officer",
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
    "SHS_GA4_MEASUREMENT_ID",
    "SHS_GOOGLE_ADS_ID",
    "SHS_ELEVENLABS_AGENT_ID",
    "discovery_call_cta_click",
    "booking_form_submit",
    "ai_agent_loaded",
    "googletagmanager.com/gtag/js",
    "unpkg.com/@elevenlabs/convai-widget-embed",
    "elevenlabs-convai",
    "Plus Jakarta Sans",
    "family=Inter",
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
        if re.search(r"(?<![A-Za-z])SHi(?![A-Za-z])", text):
            errors.append(f"{relative} contains SHi")
        blob_parts.append(text)

    blob = "\n".join(blob_parts)
    if "ā" not in blob:
        errors.append("Vā macron is missing from the site text")
    for phrase in REQUIRED:
        if phrase not in blob:
            errors.append(f"missing required copy: {phrase}")

    for rel in PAGES:
        page = (ROOT / rel).read_text(encoding="utf-8")
        prefix = "" if rel == "index.html" else "../"
        for needle in (
            "<title>",
            'name="description"',
            'rel="canonical"',
            'property="og:title"',
            'property="og:description"',
            'property="og:url"',
            'name="twitter:card"',
            'rel="preconnect"',
            "display=swap",
            f'href="{prefix}assets/va-site.css"',
            f'src="{prefix}assets/va-site.js"',
            f'src="{prefix}assets/analytics-config.js"',
            f'src="{prefix}assets/ai-agent-config.js"',
            'href="#main"',
            "<header",
            "<main",
            "<footer",
        ):
            if needle not in page:
                errors.append(f"{rel} missing {needle}")
        if f'href="{CANONICAL[rel]}"' not in page:
            errors.append(f"{rel} canonical is not {CANONICAL[rel]}")
        if re.search(r'(?:href|src)="/(?!/)', page):
            errors.append(f"{rel} uses a root-absolute link")
        for src in re.findall(r'(?:src|href)="([^"]+)"', page):
            if src.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            target = (ROOT / rel).parent / src.split("#")[0].split("?")[0]
            if src.endswith("/") or src.endswith(".html") or src.startswith("assets/") or src.startswith("../"):
                if not target.exists() and not (target / "index.html").exists():
                    errors.append(f"{rel} missing target {src}")

    home = (ROOT / "index.html").read_text(encoding="utf-8")
    if '"@type": "Organization"' not in home or '"@type": "WebSite"' not in home:
        errors.append("home is missing Organization or WebSite structured data")

    book = (ROOT / "book/index.html").read_text(encoding="utf-8")
    if 'id="discovery-form"' not in book:
        errors.append("book page is missing the discovery form")

    css = (ROOT / "assets/va-site.css").read_text(encoding="utf-8")
    for line in css.splitlines():
        if not re.search(r"(^|[^-])background(-color)?\s*:", line):
            continue
        if re.search(r"#091325|var\(--va-navy\)|#111827|#111\b", line):
            if "swatch-master" in line or ".tier-card.master" in line:
                continue
            errors.append(f"dark background in va-site.css: {line.strip()}")

    sitemap = ElementTree.parse(ROOT / "sitemap.xml")
    locs = [node.text.strip() for node in sitemap.getroot().iter() if node.tag.endswith("loc")]
    if locs != list(CANONICAL.values()):
        errors.append(f"sitemap locs differ: {locs}")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://socialhealthsystems.com/sitemap.xml" not in robots:
        errors.append("robots.txt is missing the sitemap URL")

    if errors:
        print("\n".join(errors))
        return 1
    print("launch check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
