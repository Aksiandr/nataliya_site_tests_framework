import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html


@pytest.fixture(scope="module")
def spanish_home_soup():
    return parse_html(get("/es/").text)
