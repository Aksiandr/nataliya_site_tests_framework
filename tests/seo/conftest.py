import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html


@pytest.fixture
def page_soup(request):
    response = get(request.param)
    assert response.status_code == 200, f"Cannot inspect {request.param}: status {response.status_code}"
    return request.param, parse_html(response.text)
