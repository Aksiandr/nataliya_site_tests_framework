"""Read-only production checks. No clicks, submissions or external navigation."""
import pytest
from playwright.sync_api import Page, expect

from framework.playwright_helpers import goto


pytestmark = [pytest.mark.functionality, pytest.mark.ui]
CONTACTS = [
    ("/es/contacto/", "Enviar"),
    ("/ua/kontakty/", "Надіслати"),
    ("/ru/kontakty/", "Отправить"),
]


@pytest.mark.parametrize("path,send_label", CONTACTS)
def test_one_email_action_and_short_message(page: Page, path: str, send_label: str) -> None:
    goto(page, path)
    form = page.locator("main form")
    expect(form).to_have_count(1)
    for name in ("name", "phone", "email", "procedure", "message"):
        expect(form.locator(f'[name="{name}"]')).to_be_visible()
    for name in ("name", "procedure", "message"):
        expect(form.locator(f'[name="{name}"][required]')).to_have_count(1)
    expect(form.locator("textarea")).to_have_count(1)
    message = form.locator('textarea[name="message"]')
    assert int(message.get_attribute("minlength") or 0) <= 1
    expect(form.locator("button, input[type=submit]")).to_have_count(1)
    send = form.get_by_role("button", name=send_label, exact=True)
    expect(send).to_be_visible()
    expect(send).to_be_enabled()
    expect(send).to_have_attribute("type", "submit")
    expect(form.locator('a[href^="mailto:"], a[href*="wa.me/"], a[href*="t.me/"]')).to_have_count(0)


@pytest.mark.parametrize("path", [path for path, _ in CONTACTS])
def test_direct_links_in_contact_details(page: Page, path: str) -> None:
    goto(page, path)
    for destination in ("https://wa.me/34647288845", "https://t.me/NHutsul",
                        "mailto:nhutsul@gmail.com", "tel:+34647288845"):
        expect(page.locator(f'main aside a[href="{destination}"]')).to_be_visible()
