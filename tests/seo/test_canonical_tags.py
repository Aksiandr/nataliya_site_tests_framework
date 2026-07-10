import pytest

from framework.config import BASE_URL
from framework.seo_helpers import get_canonical
from framework.urls import IMPORTANT_PAGES


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_canonical_tag_exists(page_soup) -> None:
    path, soup = page_soup
    assert get_canonical(soup), f"Missing canonical: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_canonical_url_starts_with_base_url(page_soup) -> None:
    path, soup = page_soup
    assert get_canonical(soup).startswith(BASE_URL), f"External canonical: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_canonical_url_has_trailing_slash(page_soup) -> None:
    path, soup = page_soup
    assert get_canonical(soup).endswith("/"), f"Canonical has no trailing slash: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_canonical_url_does_not_contain_legacy_html(page_soup) -> None:
    path, soup = page_soup
    assert ".html" not in get_canonical(soup), f"Legacy canonical: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_canonical_url_does_not_contain_uk_alias(page_soup) -> None:
    path, soup = page_soup
    assert "/uk/" not in get_canonical(soup), f"/uk/ canonical: {path}"
