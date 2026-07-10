import re

import pytest

from framework.link_helpers import is_mailto_link


@pytest.mark.functionality
def test_email_links_use_mailto_scheme(contact_hrefs) -> None:
    links = [href for href in contact_hrefs if is_mailto_link(href)]
    assert links and all(href.startswith("mailto:") for href in links)


@pytest.mark.functionality
def test_email_links_contain_valid_email_format(contact_hrefs) -> None:
    links = [href.removeprefix("mailto:").split("?", 1)[0] for href in contact_hrefs if is_mailto_link(href)]
    assert all(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value) for value in links)
