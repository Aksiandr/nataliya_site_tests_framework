import pytest

from framework.link_helpers import is_telegram_link


@pytest.mark.functionality
def test_telegram_links_use_valid_href(contact_hrefs) -> None:
    links = [href for href in contact_hrefs if is_telegram_link(href)]
    assert links and all(href.startswith(("http://", "https://")) for href in links)


@pytest.mark.functionality
def test_telegram_links_are_not_empty(contact_hrefs) -> None:
    assert all(href.strip() for href in contact_hrefs if is_telegram_link(href))
