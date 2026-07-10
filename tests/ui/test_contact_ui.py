import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


@pytest.mark.ui
def test_contact_page_ui_loads(page: Page) -> None:
    goto(page, "/es/contacto/")


@pytest.mark.ui
def test_contact_page_ui_has_contact_methods(page: Page) -> None:
    goto(page, "/es/contacto/")
    assert page.locator("a[href^='mailto:'], a[href^='tel:'], a[href*='wa.me']").count() >= 3


@pytest.mark.ui
def test_contact_page_ui_has_contact_form_or_whatsapp_cta(page: Page) -> None:
    goto(page, "/es/contacto/")
    assert page.locator("form, a[href*='wa.me']:visible").count() >= 1
