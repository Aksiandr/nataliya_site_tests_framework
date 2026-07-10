from time import time_ns

import pytest

from framework.http_client import get


@pytest.fixture(scope="module")
def unknown_response():
    return get(f"/qa-test-unknown-page-{time_ns()}", follow_redirects=False)


@pytest.mark.api
@pytest.mark.critical
def test_unknown_page_status_code_returns_404(unknown_response) -> None:
    assert unknown_response.status_code == 404


@pytest.mark.api
def test_unknown_page_body_contains_noindex(unknown_response) -> None:
    assert "noindex" in unknown_response.text.lower()


@pytest.mark.api
def test_unknown_page_body_links_to_spanish_homepage(unknown_response) -> None:
    assert "/es/" in unknown_response.text


@pytest.mark.api
def test_unknown_page_body_links_to_ukrainian_homepage(unknown_response) -> None:
    assert "/ua/" in unknown_response.text


@pytest.mark.api
def test_unknown_page_does_not_redirect_to_spanish_homepage(unknown_response) -> None:
    assert unknown_response.headers.get("location") != "/es/"
