"""Fetch National Coverage Determinations from the public CMS Coverage API and cache them.

API docs: https://api.coverage.cms.gov/  (no key needed for NCD endpoints)
"""

from __future__ import annotations

import html
import json
import re
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://api.coverage.cms.gov/v1"
NCD_LIST = f"{BASE}/reports/national-coverage-ncd/"

# Sections we index. `ama_statement` is deliberately excluded (AMA-copyrighted CPT text).
TEXT_FIELDS = (
    "item_service_description",
    "indications_limitations",
    "other_text",
)


def _get_json(url: str, timeout: float = 30.0) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "coverage-assistant/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def fetch_all(raw_dir: Path, delay_s: float = 0.2, force: bool = False) -> int:
    """Download every NCD to raw_dir/<document_id>-v<version>.json. Returns count fetched."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    listing = _get_json(NCD_LIST)["data"]
    fetched = 0
    for row in listing:
        path = raw_dir / f"{row['document_id']}-v{row['document_version']}.json"
        if path.exists() and not force:
            continue
        doc = _get_json(BASE + row["url"])
        path.write_text(json.dumps(doc["data"][0], indent=1), encoding="utf-8")
        fetched += 1
        time.sleep(delay_s)  # be polite to a public API
    return fetched


class _TextExtractor(HTMLParser):
    BLOCK = {"p", "li", "br", "div", "tr", "h1", "h2", "h3", "h4", "ul", "ol", "table"}

    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "li":
            self.parts.append("\n- ")
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)


def clean_html(raw: str | None) -> str:
    """CMS fields are HTML that is itself HTML-escaped (`&lt;p&gt;`). Unescape, strip tags, normalise whitespace."""
    if not raw:
        return ""
    unescaped = html.unescape(raw)
    if "&lt;" in unescaped or "&gt;" in unescaped:  # double-escaped
        unescaped = html.unescape(unescaped)
    parser = _TextExtractor()
    parser.feed(unescaped)
    text = "".join(parser.parts)
    text = re.sub(r"[ \t\xa0]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def load_raw(raw_dir: Path) -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(raw_dir.glob("*.json"))]
