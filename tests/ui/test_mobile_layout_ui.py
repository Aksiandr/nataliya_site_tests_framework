import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


@pytest.fixture
def mobile_page(page: Page):
    page.set_viewport_size({"width": 390, "height": 844})
    return page


@pytest.mark.ui
def test_mobile_spanish_homepage_has_visible_header(mobile_page) -> None:
    goto(mobile_page, "/es/")
    assert mobile_page.locator("header:visible").count() == 1


@pytest.mark.ui
def test_mobile_contact_page_has_visible_cta(mobile_page) -> None:
    goto(mobile_page, "/es/contacto/")
    assert mobile_page.locator("a[href*='wa.me']:visible, button:visible").count() >= 1


@pytest.mark.ui
def test_mobile_navigation_can_be_opened_if_menu_button_exists(mobile_page) -> None:
    goto(mobile_page, "/es/")
    button = mobile_page.locator("button[aria-label*='men' i]:visible, .menu-toggle:visible").first
    if button.count():
        button.click()
        assert mobile_page.locator("nav:visible").count() >= 1
