import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html
from framework.urls import IMPORTANT_PAGES


@pytest.mark.accessibility
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_images_have_alt_attribute(path) -> None:
    missing = [str(tag)[:120] for tag in parse_html(get(path).text).select("img:not([alt])")]
    assert not missing, f"Images without alt on {path}: {missing}"
