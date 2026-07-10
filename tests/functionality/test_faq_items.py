import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html


def faq_parts():
    soup = parse_html(get("/es/faq/").text)
    return soup.select("details summary, .faq-question, [itemprop='name']"), soup.select("details > *:not(summary), .faq-answer, [itemprop='acceptedAnswer']")


@pytest.mark.functionality
def test_faq_page_contains_questions() -> None:
    assert faq_parts()[0]


@pytest.mark.functionality
def test_faq_page_contains_answers() -> None:
    assert faq_parts()[1]


@pytest.mark.functionality
def test_faq_questions_are_not_empty() -> None:
    assert all(tag.get_text(" ", strip=True) for tag in faq_parts()[0])


@pytest.mark.functionality
def test_faq_answers_are_not_empty() -> None:
    assert all(tag.get_text(" ", strip=True) for tag in faq_parts()[1])
