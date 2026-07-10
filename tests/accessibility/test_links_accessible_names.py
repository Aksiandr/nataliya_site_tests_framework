import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html
from framework.urls import IMPORTANT_PAGES


@pytest.mark.accessibility
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_links_have_accessible_text_or_label(path) -> None:
    soup = parse_html(get(path).text)
    bad = [tag for tag in soup.select("a[href]") if not (tag.get_text(" ", strip=True) or tag.get("aria-label") or tag.select_one("img[alt]"))]
    assert not bad, f"Links without accessible names on {path}: {len(bad)}"
