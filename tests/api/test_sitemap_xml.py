import pytest

from framework.config import BASE_URL
from framework.http_client import get, get_absolute
from framework.sitemap_helpers import assert_sitemap_url_is_canonical, extract_sitemap_urls, parse_sitemap_xml
from framework.urls import SERVICE_PAGES_ES


@pytest.fixture(scope="module")
def sitemap_response():
    return get("/sitemap.xml")


@pytest.fixture(scope="module")
def sitemap_urls(sitemap_response):
    return extract_sitemap_urls(sitemap_response.text)


@pytest.mark.api
@pytest.mark.critical
def test_sitemap_xml_status_code_returns_200(sitemap_response) -> None:
    assert sitemap_response.status_code == 200


@pytest.mark.api
def test_sitemap_xml_body_is_not_empty(sitemap_response) -> None:
    assert sitemap_response.text.strip()


@pytest.mark.api
def test_sitemap_xml_has_valid_root_element(sitemap_response) -> None:
    assert parse_sitemap_xml(sitemap_response.text).tag.endswith(("urlset", "sitemapindex"))


@pytest.mark.api
def test_sitemap_xml_contains_spanish_homepage(sitemap_urls) -> None:
    assert f"{BASE_URL}/es/" in sitemap_urls


@pytest.mark.api
def test_sitemap_xml_contains_ukrainian_homepage(sitemap_urls) -> None:
    assert f"{BASE_URL}/ua/" in sitemap_urls


@pytest.mark.api
def test_sitemap_xml_contains_service_pages(sitemap_urls) -> None:
    for path in SERVICE_PAGES_ES:
        assert f"{BASE_URL}{path}" in sitemap_urls, f"Missing sitemap URL: {path}"


@pytest.mark.api
@pytest.mark.critical
def test_sitemap_xml_does_not_contain_legacy_html_urls(sitemap_urls) -> None:
    assert all(".html" not in url for url in sitemap_urls)


@pytest.mark.api
def test_sitemap_xml_does_not_contain_uk_alias_urls(sitemap_urls) -> None:
    assert all("/uk/" not in url for url in sitemap_urls)


@pytest.mark.api
def test_sitemap_xml_does_not_contain_no_slash_duplicates(sitemap_urls) -> None:
    assert all(url.endswith("/") for url in sitemap_urls)


@pytest.mark.api
def test_sitemap_xml_urls_return_200(sitemap_urls) -> None:
    for url in sitemap_urls[:50]:
        assert get_absolute(url).status_code == 200, f"Sitemap URL is not 200: {url}"


@pytest.mark.api
def test_sitemap_xml_urls_are_canonical(sitemap_urls) -> None:
    for url in sitemap_urls:
        assert_sitemap_url_is_canonical(url)
