import re

import pytest

from framework.http_client import get


@pytest.fixture(scope="module")
def contact_body():
    return get("/es/contacto/").text


@pytest.mark.content
def test_contact_page_contains_phone_number(contact_body) -> None:
    assert re.search(r"\+?\d[\d\s()-]{7,}", contact_body)


@pytest.mark.content
def test_contact_page_contains_email(contact_body) -> None:
    assert re.search(r"[\w.+-]+@[\w.-]+\.\w+", contact_body)


@pytest.mark.content
@pytest.mark.parametrize(
    "text",
    ["WhatsApp", "Telegram", "Almería", "Aguadulce", "Qué enviar en el primer mensaje"],
)
def test_contact_page_contains_expected_text(contact_body, text) -> None:
    assert text.lower() in contact_body.lower(), f"Missing contact-page text: {text}"
