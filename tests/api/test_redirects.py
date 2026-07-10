import pytest

from framework.http_client import build_url, get
from framework.urls import EXPECTED_REDIRECTS


@pytest.mark.api
@pytest.mark.critical
@pytest.mark.parametrize("source, expected", EXPECTED_REDIRECTS.items())
def test_redirect_rule_returns_permanent_redirect(source: str, expected: str) -> None:
    response = get(source, follow_redirects=False)
    assert response.status_code in {301, 308}, (
        f"Expected permanent redirect for {source}, got {response.status_code}"
    )


@pytest.mark.api
@pytest.mark.critical
@pytest.mark.parametrize("source, expected", EXPECTED_REDIRECTS.items())
def test_redirect_rule_location_matches_expected_target(source: str, expected: str) -> None:
    response = get(source, follow_redirects=False)
    location = response.headers.get("location")
    assert location, f"Redirect for {source} has no Location header"
    assert location in {expected, build_url(expected)}, (
        f"Expected {source} to redirect to {expected}, got {location}"
    )


@pytest.mark.api
@pytest.mark.parametrize("source", [path for path in EXPECTED_REDIRECTS if ".html" in path])
def test_legacy_html_url_does_not_return_200(source: str) -> None:
    assert get(source, follow_redirects=False).status_code != 200


@pytest.mark.api
def test_unknown_url_does_not_redirect_to_spanish_homepage() -> None:
    response = get("/qa-unknown-redirect-check", follow_redirects=False)
    assert response.status_code == 404
    assert response.headers.get("location") != "/es/"
