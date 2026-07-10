import pytest

from framework.http_client import get, get_absolute
from framework.seo_helpers import get_hreflang_links, parse_html
from framework.urls import MULTILINGUAL_PAIRS


def links(path):
    return get_hreflang_links(parse_html(get(path).text))


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_spanish_page_has_es_hreflang(spanish_path, ukrainian_path) -> None:
    assert "es" in links(spanish_path)


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_spanish_page_has_uk_hreflang(spanish_path, ukrainian_path) -> None:
    assert "uk" in links(spanish_path)


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_spanish_page_has_x_default_hreflang(spanish_path, ukrainian_path) -> None:
    assert "x-default" in links(spanish_path)


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_ukrainian_page_has_es_hreflang(spanish_path, ukrainian_path) -> None:
    assert "es" in links(ukrainian_path)


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_ukrainian_page_has_uk_hreflang(spanish_path, ukrainian_path) -> None:
    assert "uk" in links(ukrainian_path)


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_page_does_not_use_ua_as_hreflang_language_code(spanish_path, ukrainian_path) -> None:
    assert "ua" not in links(spanish_path) and "ua" not in links(ukrainian_path)


@pytest.mark.seo
@pytest.mark.parametrize("spanish_path, ukrainian_path", MULTILINGUAL_PAIRS)
def test_multilingual_hreflang_targets_return_200(spanish_path, ukrainian_path) -> None:
    for href in links(spanish_path).values():
        assert get_absolute(href).status_code == 200, f"Broken hreflang target: {href}"
