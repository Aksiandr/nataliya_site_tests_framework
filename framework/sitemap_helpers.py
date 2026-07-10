from __future__ import annotations

import xml.etree.ElementTree as ET
from urllib.parse import urlparse


def parse_sitemap_xml(xml_text: str) -> ET.Element:
    return ET.fromstring(xml_text)


def extract_sitemap_urls(xml_text: str) -> list[str]:
    root = parse_sitemap_xml(xml_text)
    return [element.text.strip() for element in root.iter() if element.tag.endswith("loc") and element.text]


def assert_sitemap_url_is_canonical(url: str) -> None:
    parsed = urlparse(url)
    assert parsed.scheme == "https", f"Sitemap URL is not HTTPS: {url}"
    assert parsed.query == "", f"Sitemap URL contains query parameters: {url}"
    assert parsed.path.endswith("/"), f"Sitemap URL has no trailing slash: {url}"


def assert_sitemap_url_is_not_legacy(url: str) -> None:
    assert ".html" not in url, f"Legacy HTML URL in sitemap: {url}"
    assert "/uk/" not in url, f"Legacy /uk/ URL in sitemap: {url}"
