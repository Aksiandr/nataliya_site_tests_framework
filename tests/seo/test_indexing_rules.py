import pytest

from framework.http_client import get
from framework.robots_helpers import has_disallow_for_path
from framework.seo_helpers import get_meta_robots, parse_html
from framework.urls import EXPECTED_REDIRECTS, IMPORTANT_PAGES


@pytest.mark.seo
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_does_not_have_noindex(path) -> None:
    assert "noindex" not in get_meta_robots(parse_html(get(path).text))


@pytest.mark.seo
def test_404_page_has_noindex() -> None:
    assert "noindex" in get("/qa-indexing-404", follow_redirects=False).text.lower()


@pytest.mark.seo
@pytest.mark.parametrize("path", [p for p in EXPECTED_REDIRECTS if ".html" in p])
def test_legacy_html_pages_are_not_indexable(path) -> None:
    assert get(path, follow_redirects=False).status_code in {301, 308}


@pytest.mark.seo
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_robots_txt_does_not_disallow_important_pages(path) -> None:
    assert not has_disallow_for_path(get("/robots.txt").text, path)
