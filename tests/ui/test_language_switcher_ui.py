import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


@pytest.mark.ui
@pytest.mark.parametrize("start, target", [("/es/", "/ua/"), ("/ua/", "/es/")])
def test_language_switcher_ui_switches_language(page: Page, start, target) -> None:
    goto(page, start)
    link = page.locator(f"a[href*='{target}']:visible").first
    assert link.count() == 1
    link.click()
    page.wait_for_load_state("domcontentloaded")
    assert target in page.url


@pytest.mark.ui
def test_language_switcher_ui_does_not_use_uk_alias_url(page: Page) -> None:
    goto(page, "/es/")
    assert page.locator("a[href*='/uk/']").count() == 0
