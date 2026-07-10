import pytest

from framework.seo_helpers import get_canonical, get_open_graph_tags
from framework.urls import IMPORTANT_PAGES


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_open_graph_title_exists(page_soup) -> None:
    path, soup = page_soup
    assert get_open_graph_tags(soup).get("og:title"), f"Missing og:title: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_open_graph_description_exists(page_soup) -> None:
    path, soup = page_soup
    assert get_open_graph_tags(soup).get("og:description"), f"Missing og:description: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_open_graph_url_matches_canonical_when_present(page_soup) -> None:
    path, soup = page_soup
    og_url = get_open_graph_tags(soup).get("og:url")
    assert not og_url or og_url == get_canonical(soup), f"og:url differs from canonical: {path}"


@pytest.mark.seo
@pytest.mark.parametrize("page_soup", IMPORTANT_PAGES, indirect=True)
def test_important_page_open_graph_type_exists(page_soup) -> None:
    path, soup = page_soup
    assert get_open_graph_tags(soup).get("og:type"), f"Missing og:type: {path}"
