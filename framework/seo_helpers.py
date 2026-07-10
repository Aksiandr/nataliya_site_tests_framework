from __future__ import annotations

import json

from bs4 import BeautifulSoup, Tag


def parse_html(html: str) -> BeautifulSoup:
    return BeautifulSoup(html, "lxml")


def get_title(soup: BeautifulSoup) -> str:
    return soup.title.get_text(strip=True) if soup.title else ""


def get_meta_description(soup: BeautifulSoup) -> str:
    tag = soup.select_one('meta[name="description" i]')
    return str(tag.get("content", "")).strip() if tag else ""


def get_canonical(soup: BeautifulSoup) -> str:
    tag = soup.select_one('link[rel~="canonical"]')
    return str(tag.get("href", "")).strip() if tag else ""


def get_h1_tags(soup: BeautifulSoup) -> list[Tag]:
    return list(soup.find_all("h1"))


def get_hreflang_links(soup: BeautifulSoup) -> dict[str, str]:
    return {
        str(tag.get("hreflang", "")).lower(): str(tag.get("href", ""))
        for tag in soup.select("link[rel~=alternate][hreflang]")
    }


def get_open_graph_tags(soup: BeautifulSoup) -> dict[str, str]:
    return {
        str(tag.get("property", "")).lower(): str(tag.get("content", "")).strip()
        for tag in soup.select('meta[property^="og:"]')
    }


def get_json_ld_blocks(soup: BeautifulSoup) -> list[object]:
    blocks = []
    for tag in soup.select('script[type="application/ld+json"]'):
        if tag.string and tag.string.strip():
            blocks.append(json.loads(tag.string))
    return blocks


def get_meta_robots(soup: BeautifulSoup) -> str:
    tag = soup.select_one('meta[name="robots" i]')
    return str(tag.get("content", "")).lower() if tag else ""
