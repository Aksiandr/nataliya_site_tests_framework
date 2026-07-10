import pytest

from framework.http_client import get
from framework.robots_helpers import has_disallow_for_path, has_sitemap_directive


@pytest.fixture(scope="module")
def robots_response():
    return get("/robots.txt")


@pytest.mark.api
@pytest.mark.critical
def test_robots_txt_status_code_returns_200(robots_response) -> None:
    assert robots_response.status_code == 200


@pytest.mark.api
def test_robots_txt_body_is_not_empty(robots_response) -> None:
    assert robots_response.text.strip()


@pytest.mark.api
@pytest.mark.critical
def test_robots_txt_contains_sitemap_directive(robots_response) -> None:
    assert has_sitemap_directive(robots_response.text)


@pytest.mark.api
def test_robots_txt_allows_public_site(robots_response) -> None:
    assert "disallow: /\n" not in robots_response.text.lower()


@pytest.mark.api
def test_robots_txt_does_not_block_spanish_pages(robots_response) -> None:
    assert not has_disallow_for_path(robots_response.text, "/es/")


@pytest.mark.api
def test_robots_txt_does_not_block_ukrainian_pages(robots_response) -> None:
    assert not has_disallow_for_path(robots_response.text, "/ua/")
