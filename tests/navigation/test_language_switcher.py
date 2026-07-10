import pytest

from framework.http_client import get, get_absolute
from framework.link_helpers import extract_internal_links
from framework.seo_helpers import parse_html


def switcher_links(path):
    return extract_internal_links(parse_html(get(path).text))


@pytest.mark.navigation
def test_language_switcher_contains_spanish_link() -> None:
    assert any("/es/" in url for url in switcher_links("/ua/"))


@pytest.mark.navigation
def test_language_switcher_contains_ukrainian_link() -> None:
    assert any("/ua/" in url for url in switcher_links("/es/"))


@pytest.mark.navigation
@pytest.mark.parametrize("path, fragment", [("/ua/", "/es/"), ("/es/", "/ua/")])
def test_language_switcher_link_returns_200(path, fragment) -> None:
    url = next(url for url in switcher_links(path) if fragment in url)
    assert get_absolute(url).status_code == 200


@pytest.mark.navigation
def test_language_switcher_does_not_point_to_uk_alias() -> None:
    assert all("/uk/" not in url for url in switcher_links("/es/"))
