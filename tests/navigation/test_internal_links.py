import pytest

from framework.http_client import get, get_absolute
from framework.link_helpers import extract_internal_links
from framework.seo_helpers import parse_html
from framework.urls import IMPORTANT_PAGES


def links(path):
    return extract_internal_links(parse_html(get(path).text))


@pytest.mark.navigation
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_internal_links_do_not_return_404(path) -> None:
    for url in links(path)[:25]:
        assert get_absolute(url).status_code != 404, f"Broken internal link on {path}: {url}"


@pytest.mark.navigation
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_internal_links_do_not_point_to_legacy_html(path) -> None:
    assert all(".html" not in url for url in links(path))


@pytest.mark.navigation
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_internal_links_do_not_point_to_uk_alias(path) -> None:
    assert all("/uk/" not in url for url in links(path))
