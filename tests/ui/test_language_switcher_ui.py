import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


@pytest.mark.ui
@pytest.mark.parametrize("start, target", [
    ("/es/", "/ua/"), ("/ua/", "/es/"),
    ("/es/", "/ru/"), ("/ru/", "/es/"),
    ("/ua/", "/ru/"), ("/ru/", "/ua/"),
])
def test_language_switcher_ui_switches_language(page: Page, start, target) -> None:
    goto(page, start)
    picker = page.locator("details.locale-picker")
    picker.locator("summary").click()
    link = picker.locator(f"a[href='{target}']")
    assert link.is_visible()
    link.click()
    page.wait_for_load_state("domcontentloaded")
    assert page.url.endswith(target)


@pytest.mark.ui
def test_language_switcher_ui_does_not_use_uk_alias_url(page: Page) -> None:
    goto(page, "/es/")
    assert page.locator("a[href*='/uk/']").count() == 0
