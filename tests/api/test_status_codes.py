import pytest

from framework.http_client import get
from framework.urls import IMPORTANT_PAGES, LEGAL_PAGES, SPANISH_SERVICE_PAGES, UKRAINIAN_CORE_PAGES


@pytest.mark.api
@pytest.mark.critical
@pytest.mark.smoke
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_important_page_status_code_returns_200(path: str) -> None:
    response = get(path)
    assert response.status_code == 200, (
        f"Expected {path} to return 200, got {response.status_code} "
        f"at {response.url}"
    )


@pytest.mark.api
@pytest.mark.parametrize("path", SPANISH_SERVICE_PAGES)
def test_spanish_service_page_status_code_returns_200(path: str) -> None:
    assert get(path).status_code == 200, f"Spanish service page is not 200: {path}"


@pytest.mark.api
@pytest.mark.parametrize("path", UKRAINIAN_CORE_PAGES)
def test_ukrainian_core_page_status_code_returns_200(path: str) -> None:
    assert get(path).status_code == 200, f"Ukrainian core page is not 200: {path}"


@pytest.mark.api
@pytest.mark.parametrize("path", LEGAL_PAGES)
def test_legal_page_status_code_returns_200(path: str) -> None:
    assert get(path).status_code == 200, f"Legal page is not 200: {path}"
