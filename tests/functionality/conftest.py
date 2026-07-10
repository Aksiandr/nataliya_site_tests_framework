import pytest

from framework.http_client import get
from framework.link_helpers import extract_links
from framework.seo_helpers import parse_html


@pytest.fixture(scope="module")
def contact_hrefs():
    return extract_links(parse_html(get("/es/contacto/").text))
