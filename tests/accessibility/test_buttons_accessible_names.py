import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html
from framework.urls import IMPORTANT_PAGES


@pytest.mark.accessibility
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_buttons_have_visible_text_or_aria_label(path) -> None:
    soup = parse_html(get(path).text)
    bad = [tag for tag in soup.select("button") if not (tag.get_text(" ", strip=True) or tag.get("aria-label") or tag.get("title"))]
    assert not bad, f"Buttons without accessible names on {path}: {len(bad)}"
