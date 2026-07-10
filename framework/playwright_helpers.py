from __future__ import annotations

from playwright.sync_api import Page, Response

from framework.http_client import build_url


def goto(page: Page, path: str) -> Response:
    response = page.goto(build_url(path), wait_until="domcontentloaded")
    assert response is not None, f"Browser returned no response for {path}"
    assert response.ok, f"Browser request for {path} returned {response.status}"
    return response


def get_visible_links(page: Page):
    return page.locator("a:visible[href]")


def assert_page_has_h1(page: Page) -> None:
    assert page.locator("h1").count() >= 1, f"No H1 found on {page.url}"
