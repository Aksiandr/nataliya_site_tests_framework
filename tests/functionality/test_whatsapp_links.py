from urllib.parse import urlparse

import pytest

from framework.link_helpers import is_whatsapp_link


@pytest.fixture
def whatsapp_links(contact_hrefs):
    return [href for href in contact_hrefs if is_whatsapp_link(href)]


@pytest.mark.functionality
def test_whatsapp_links_use_valid_href(whatsapp_links) -> None:
    assert all(urlparse(href).scheme in {"http", "https"} for href in whatsapp_links)


@pytest.mark.functionality
def test_whatsapp_links_contain_phone_or_message(whatsapp_links) -> None:
    assert all(any(char.isdigit() for char in href) or "text=" in href for href in whatsapp_links)


@pytest.mark.functionality
def test_whatsapp_links_are_not_empty(whatsapp_links) -> None:
    assert whatsapp_links and all(href.strip() for href in whatsapp_links)
