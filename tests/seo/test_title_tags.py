import pytest

from framework.seo_helpers import get_title
from framework.urls import IMPORTANT_PAGES


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_title_tag_exists(page_soup) -> None:
    path, soup = page_soup
    assert soup.title is not None, f"Missing title tag: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_title_tag_is_not_empty(page_soup) -> None:
    path, soup = page_soup
    assert get_title(soup), f"Empty title tag: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_title_tag_is_not_too_long(page_soup) -> None:
    path, soup = page_soup
    assert len(get_title(soup)) <= 65, f"Title exceeds 65 characters: {path}"
