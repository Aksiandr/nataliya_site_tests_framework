import pytest

from framework.seo_helpers import get_h1_tags
from framework.urls import IMPORTANT_PAGES


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_h1_tag_exists(page_soup) -> None:
    path, soup = page_soup
    assert get_h1_tags(soup), f"Missing H1: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_has_exactly_one_h1(page_soup) -> None:
    path, soup = page_soup
    assert len(get_h1_tags(soup)) == 1, f"Expected one H1: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_h1_text_is_not_empty(page_soup) -> None:
    path, soup = page_soup
    assert get_h1_tags(soup)[0].get_text(" ", strip=True), f"Empty H1: {path}"
