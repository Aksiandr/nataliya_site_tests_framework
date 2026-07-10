import pytest

from framework.http_client import get_absolute
from framework.link_helpers import extract_internal_links


@pytest.mark.navigation
@pytest.mark.parametrize("fragment", ["/servicios/", "/contacto/", "/faq/"])
def test_header_navigation_contains_expected_link(spanish_home_soup, fragment) -> None:
    assert any(fragment in url for url in extract_internal_links(spanish_home_soup))


@pytest.mark.navigation
def test_header_navigation_links_return_200(spanish_home_soup) -> None:
    for url in extract_internal_links(spanish_home_soup)[:20]:
        assert get_absolute(url).status_code == 200, f"Broken header/home link: {url}"
