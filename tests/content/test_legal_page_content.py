import pytest

from framework.http_client import get
from framework.seo_helpers import get_h1_tags, get_title, parse_html
from framework.urls import LEGAL_PAGES


@pytest.mark.content
@pytest.mark.parametrize("path", LEGAL_PAGES)
def test_legal_page_status_code_returns_200(path) -> None:
    assert get(path).status_code == 200


@pytest.mark.content
@pytest.mark.parametrize("path", LEGAL_PAGES)
def test_legal_page_has_title(path) -> None:
    assert get_title(parse_html(get(path).text))


@pytest.mark.content
@pytest.mark.parametrize("path", LEGAL_PAGES)
def test_legal_page_has_h1(path) -> None:
    assert get_h1_tags(parse_html(get(path).text))


@pytest.mark.content
@pytest.mark.parametrize("path", LEGAL_PAGES)
def test_legal_page_has_non_empty_body_text(path) -> None:
    assert len(parse_html(get(path).text).get_text(" ", strip=True)) >= 200
