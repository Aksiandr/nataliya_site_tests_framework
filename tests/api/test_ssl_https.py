import httpx
import pytest

from framework.config import BASE_URL, REQUEST_TIMEOUT


@pytest.mark.api
def test_base_url_uses_https() -> None:
    assert BASE_URL.startswith("https://")


@pytest.mark.api
def test_http_url_redirects_to_https_if_http_is_accessible() -> None:
    try:
        response = httpx.get(BASE_URL.replace("https://", "http://", 1), follow_redirects=False, timeout=REQUEST_TIMEOUT)
    except httpx.HTTPError as error:
        pytest.xfail(f"HTTP endpoint is inaccessible in this environment: {error}")
    assert response.status_code in {301, 302, 307, 308}
    assert response.headers.get("location", "").startswith("https://")
