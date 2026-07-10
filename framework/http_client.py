from __future__ import annotations

from urllib.parse import urljoin

import httpx

from framework.config import BASE_URL, REQUEST_TIMEOUT

HEADERS = {"User-Agent": "nataliya-site-tests/0.1"}


def build_url(path: str) -> str:
    """Build an absolute site URL from a route path."""
    return urljoin(f"{BASE_URL}/", path.lstrip("/"))


def get(path: str, follow_redirects: bool = True) -> httpx.Response:
    """GET a route on the configured site."""
    return get_absolute(build_url(path), follow_redirects=follow_redirects)


def get_absolute(url: str, follow_redirects: bool = True) -> httpx.Response:
    """GET an absolute URL using the framework's standard settings."""
    return httpx.get(
        url,
        follow_redirects=follow_redirects,
        timeout=REQUEST_TIMEOUT,
        headers=HEADERS,
    )


def head(path: str, follow_redirects: bool = False) -> httpx.Response:
    """HEAD a route on the configured site."""
    return httpx.head(
        build_url(path),
        follow_redirects=follow_redirects,
        timeout=REQUEST_TIMEOUT,
        headers=HEADERS,
    )
