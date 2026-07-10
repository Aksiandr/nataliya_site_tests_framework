import pytest

from framework.http_client import get
from framework.seo_helpers import parse_html


def parts():
    soup = parse_html(get("/es/faq/").text)
    return soup.select("details summary, .faq-question"), soup.select("details > *:not(summary), .faq-answer")


@pytest.mark.content
def test_faq_page_contains_multiple_questions() -> None:
    assert len(parts()[0]) >= 3


@pytest.mark.content
def test_faq_page_contains_multiple_answers() -> None:
    assert len(parts()[1]) >= 3


@pytest.mark.content
def test_faq_page_question_count_matches_or_is_less_than_answer_count() -> None:
    questions, answers = parts()
    assert len(questions) <= len(answers)
