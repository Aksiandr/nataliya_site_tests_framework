import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


@pytest.mark.ui
def test_faq_page_ui_loads(page: Page) -> None:
    goto(page, "/es/faq/")


@pytest.mark.ui
def test_faq_page_ui_has_question_items(page: Page) -> None:
    goto(page, "/es/faq/")
    assert page.locator("details summary, .faq-question").count() >= 1


@pytest.mark.ui
def test_faq_page_ui_has_answer_text(page: Page) -> None:
    goto(page, "/es/faq/")
    assert page.locator("details, .faq-answer").all_inner_texts()
