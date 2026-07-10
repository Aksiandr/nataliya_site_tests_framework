from __future__ import annotations

from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from framework.config import BASE_URL


def extract_links(soup: BeautifulSoup) -> list[str]:
    return [str(tag.get("href", "")).strip() for tag in soup.select("a[href]") if str(tag.get("href", "")).strip()]


def extract_internal_links(soup: BeautifulSoup) -> list[str]:
    host = urlparse(BASE_URL).netloc
    return list(dict.fromkeys(urljoin(f"{BASE_URL}/", href) for href in extract_links(soup) if urlparse(urljoin(f"{BASE_URL}/", href)).netloc == host))


def extract_external_links(soup: BeautifulSoup) -> list[str]:
    host = urlparse(BASE_URL).netloc
    return [href for href in extract_links(soup) if urlparse(urljoin(f"{BASE_URL}/", href)).netloc not in {"", host}]


def is_tel_link(href: str) -> bool:
    return href.lower().startswith("tel:")


def is_mailto_link(href: str) -> bool:
    return href.lower().startswith("mailto:")


def is_whatsapp_link(href: str) -> bool:
    value = href.lower()
    return "wa.me" in value or "whatsapp" in value


def is_telegram_link(href: str) -> bool:
    value = href.lower()
    return "t.me" in value or "telegram" in value
