import pytest

from framework.http_client import get


@pytest.mark.api
def test_html_page_content_type_is_html() -> None:
    assert "text/html" in get("/es/").headers.get("content-type", "")


@pytest.mark.api
def test_robots_txt_content_type_is_text_or_plain() -> None:
    content_type = get("/robots.txt").headers.get("content-type", "")
    assert "text/" in content_type


@pytest.mark.api
def test_sitemap_xml_content_type_is_xml_or_text() -> None:
    content_type = get("/sitemap.xml").headers.get("content-type", "")
    assert "xml" in content_type or "text/" in content_type


@pytest.mark.api
def test_redirect_response_has_location_header() -> None:
    assert get("/index.html", follow_redirects=False).headers.get("location")
