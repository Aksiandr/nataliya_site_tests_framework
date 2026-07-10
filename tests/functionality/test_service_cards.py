import pytest

from framework.http_client import get, get_absolute
from framework.link_helpers import extract_internal_links
from framework.seo_helpers import parse_html


def service_links():
    return [url for url in extract_internal_links(parse_html(get("/es/servicios/").text)) if url.rstrip("/").split("/")[-1] not in {"es", "servicios"}]


@pytest.mark.functionality
def test_services_page_contains_service_cards() -> None:
    assert len(service_links()) >= 5


@pytest.mark.functionality
def test_service_card_links_return_200() -> None:
    for url in service_links()[:15]:
        assert get_absolute(url).status_code == 200, f"Broken service link: {url}"


@pytest.mark.functionality
def test_service_card_links_do_not_point_to_legacy_html() -> None:
    assert all(".html" not in url for url in service_links())
