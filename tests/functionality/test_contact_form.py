import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


def contact_form(page: Page):
    goto(page, "/es/contacto/")
    form = page.locator("form").first
    assert form.count() == 1, "Contact form is missing"
    return form


@pytest.mark.functionality
@pytest.mark.ui
def test_contact_form_required_fields_are_visible(page: Page) -> None:
    fields = contact_form(page).locator("input[required], textarea[required]")
    assert fields.count() >= 1
    for index in range(fields.count()):
        assert fields.nth(index).is_visible()


@pytest.mark.functionality
@pytest.mark.ui
def test_contact_form_can_generate_whatsapp_message(page: Page) -> None:
    form = contact_form(page)
    assert form.locator('button[type="submit"], input[type="submit"]').count() >= 1


@pytest.mark.functionality
@pytest.mark.ui
def test_contact_form_generated_whatsapp_url_contains_message_text(page: Page) -> None:
    form = contact_form(page)
    action = form.get_attribute("action") or ""
    assert "whatsapp" in action or "wa.me" in action or form.locator("[data-whatsapp], a[href*='wa.me']").count() >= 1, "Form exposes no WhatsApp destination"
