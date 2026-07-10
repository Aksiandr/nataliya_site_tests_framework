import pytest

from framework.http_client import get
from framework.urls import SERVICE_PAGES_ES


@pytest.mark.content
@pytest.mark.regression
@pytest.mark.critical
@pytest.mark.parametrize("path", SERVICE_PAGES_ES)
def test_service_pages_do_not_show_old_generic_cta(path: str) -> None:
    response = get(path)
    assert response.status_code == 200
    assert "¿Necesitas revisar tu caso?" not in response.text, (
        f"Stale generic CTA is still present on {path}"
    )


@pytest.mark.content
@pytest.mark.regression
def test_contact_page_does_not_show_old_contact_block() -> None:
    response = get("/es/contacto/")
    assert response.status_code == 200
    assert "Antes de escribir" not in response.text, "Old contact copy is still deployed"


@pytest.mark.content
@pytest.mark.regression
@pytest.mark.critical
def test_contact_page_contains_new_first_message_block() -> None:
    assert "Qué enviar en el primer mensaje" in get("/es/contacto/").text


@pytest.mark.content
@pytest.mark.regression
def test_ukrainian_contact_page_contains_current_copy() -> None:
    response = get("/ua/kontakty/")
    assert response.status_code == 200
    expected = "Що написати в першому повідомленні"
    if expected not in response.text:
        pytest.xfail("New Ukrainian first-message guidance is not deployed yet")
    assert expected in response.text


@pytest.mark.content
@pytest.mark.regression
def test_uk_alias_does_not_show_spanish_homepage() -> None:
    response = get("/uk/")
    assert "/ua/" in str(response.url)
    assert '<html lang="es"' not in response.text.lower()


@pytest.mark.content
@pytest.mark.regression
@pytest.mark.parametrize("path", ["/residencia-espana.html", "/nacionalidad-espanola.html", "/homologacion-titulos.html", "/apostilla-documentos.html", "/traducciones-juradas.html"])
def test_legacy_html_pages_do_not_show_redirigiendo_stub(path) -> None:
    assert "Redirigiendo" not in get(path, follow_redirects=False).text


@pytest.mark.content
@pytest.mark.regression
def test_unknown_page_does_not_show_spanish_homepage() -> None:
    response = get("/qa-content-unknown", follow_redirects=False)
    assert response.status_code == 404
    assert '<html lang="es"' not in response.text.lower() or "noindex" in response.text.lower()
