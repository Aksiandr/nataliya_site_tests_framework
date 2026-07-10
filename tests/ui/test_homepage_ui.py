import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import assert_page_has_h1, goto


@pytest.mark.ui
@pytest.mark.parametrize("path", ["/es/", "/ua/"])
def test_homepage_ui_loads(page: Page, path) -> None:
    goto(page, path)
    assert page.title().strip()


@pytest.mark.ui
def test_homepage_ui_has_main_heading(page: Page) -> None:
    goto(page, "/es/")
    assert_page_has_h1(page)


@pytest.mark.ui
def test_homepage_ui_has_primary_cta(page: Page) -> None:
    goto(page, "/es/")
    assert page.locator("main a:visible, main button:visible").count() >= 1
