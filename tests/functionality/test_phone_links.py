import pytest

from framework.link_helpers import is_tel_link


@pytest.mark.functionality
def test_phone_links_use_tel_scheme(contact_hrefs) -> None:
    links = [href for href in contact_hrefs if is_tel_link(href)]
    assert links and all(href.startswith("tel:") for href in links)


@pytest.mark.functionality
def test_phone_links_are_not_empty(contact_hrefs) -> None:
    assert all(href.removeprefix("tel:").strip() for href in contact_hrefs if is_tel_link(href))
