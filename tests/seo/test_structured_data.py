import json

import pytest

from framework.http_client import get
from framework.seo_helpers import get_json_ld_blocks, parse_html
from framework.urls import IMPORTANT_PAGES, SERVICE_PAGES_ES


def blocks(path):
    return get_json_ld_blocks(parse_html(get(path).text))


@pytest.mark.seo
def test_homepage_json_ld_exists() -> None:
    assert blocks("/es/"), "Spanish homepage has no JSON-LD"


@pytest.mark.seo
def test_homepage_json_ld_contains_business_or_service_type() -> None:
    text = json.dumps(blocks("/es/"))
    assert any(value in text for value in ("ProfessionalService", "LegalService", "Organization", "LocalBusiness"))


@pytest.mark.seo
def test_faq_page_json_ld_contains_faqpage_when_faq_schema_exists() -> None:
    faq_blocks = blocks("/es/faq/")
    if faq_blocks:
        assert "FAQPage" in json.dumps(faq_blocks)


@pytest.mark.seo
@pytest.mark.parametrize("path", SERVICE_PAGES_ES)
def test_service_page_json_ld_is_valid_json_when_present(path) -> None:
    blocks(path)


@pytest.mark.seo
@pytest.mark.parametrize("path", IMPORTANT_PAGES)
def test_json_ld_blocks_are_valid_json(path) -> None:
    blocks(path)
