import pytest

from framework.http_client import get_absolute
from framework.link_helpers import extract_internal_links


@pytest.mark.navigation
def test_footer_navigation_contains_contact_link(spanish_home_soup) -> None:
    assert any("/contacto/" in url for url in extract_internal_links(spanish_home_soup))


@pytest.mark.navigation
def test_footer_navigation_contains_legal_links(spanish_home_soup) -> None:
    links = extract_internal_links(spanish_home_soup)
    assert any(value in url for url in links for value in ("privacidad", "aviso-legal", "cookies"))


@pytest.mark.navigation
def test_footer_navigation_links_return_200(spanish_home_soup) -> None:
    legal_links = [url for url in extract_internal_links(spanish_home_soup) if any(v in url for v in ("privacidad", "aviso-legal", "cookies"))]
    for url in legal_links:
        assert get_absolute(url).status_code == 200, f"Broken footer legal link: {url}"
