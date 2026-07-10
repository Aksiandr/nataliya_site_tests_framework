import pytest

from framework.seo_helpers import get_meta_description
from framework.urls import IMPORTANT_PAGES


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_meta_description_exists(page_soup) -> None:
    path, soup = page_soup
    assert soup.select_one('meta[name="description" i]'), f"Missing description: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_meta_description_is_not_empty(page_soup) -> None:
    path, soup = page_soup
    assert get_meta_description(soup), f"Empty description: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_meta_description_is_not_too_short(page_soup) -> None:
    path, soup = page_soup
    assert len(get_meta_description(soup)) >= 50, f"Description shorter than 50 characters: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_meta_description_is_not_too_long(page_soup) -> None:
    path, soup = page_soup
    assert len(get_meta_description(soup)) <= 165, f"Description exceeds 165 characters: {path}"
