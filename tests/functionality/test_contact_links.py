import pytest

from framework.link_helpers import is_mailto_link, is_tel_link, is_telegram_link, is_whatsapp_link


@pytest.mark.functionality
@pytest.mark.critical
@pytest.mark.parametrize("label, predicate", [("WhatsApp", is_whatsapp_link), ("Telegram", is_telegram_link), ("email", is_mailto_link), ("phone", is_tel_link)])
def test_contact_page_contains_contact_link(contact_hrefs, label, predicate) -> None:
    assert any(predicate(href) for href in contact_hrefs), f"Contact page has no {label} link"
