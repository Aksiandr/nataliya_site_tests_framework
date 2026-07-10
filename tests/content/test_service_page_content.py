import pytest

from framework.http_client import get
from framework.link_helpers import extract_links
from framework.seo_helpers import parse_html
from framework.urls import SERVICE_PAGES_ES

EXPECTED_TERMS = {
    "/es/residencia-espana/": ("residencia", "renovación", "tie"),
    "/es/nacionalidad-espanola/": ("nacionalidad", "expediente"),
    "/es/homologacion-titulos/": ("homologación", "estudios"),
    "/es/apostilla-documentos/": ("apostilla",),
    "/es/traducciones-juradas/": ("traducción jurada",),
}


@pytest.mark.content
@pytest.mark.parametrize("path", SERVICE_PAGES_ES)
def test_service_page_contains_specific_cta(path) -> None:
    body = get(path).text.lower()
    assert any(term in body for term in EXPECTED_TERMS[path])


@pytest.mark.content
@pytest.mark.parametrize("path", SERVICE_PAGES_ES)
def test_service_page_contains_first_message_block(path) -> None:
    assert "primer mensaje" in get(path).text.lower()


@pytest.mark.content
@pytest.mark.parametrize("path", SERVICE_PAGES_ES)
def test_service_page_contains_process_or_steps_section(path) -> None:
    body = get(path).text.lower()
    assert any(term in body for term in ("proceso", "pasos", "cómo funciona", "qué hacemos"))


@pytest.mark.content
@pytest.mark.parametrize("path", SERVICE_PAGES_ES)
def test_service_page_contains_contact_link(path) -> None:
    assert any("/contacto/" in href or "wa.me" in href for href in extract_links(parse_html(get(path).text)))
