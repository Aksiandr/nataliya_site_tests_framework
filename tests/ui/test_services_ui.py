import pytest
from playwright.sync_api import Page

from framework.playwright_helpers import goto


@pytest.mark.ui
def test_services_page_ui_loads(page: Page) -> None:
    goto(page, "/es/servicios/")


@pytest.mark.ui
def test_services_page_ui_has_service_links(page: Page) -> None:
    goto(page, "/es/servicios/")
    assert page.locator("main a[href*='/es/']:visible").count() >= 5


@pytest.mark.ui
def test_service_page_ui_has_cta_links(page: Page) -> None:
    goto(page, "/es/residencia-espana/")
    assert page.locator("a[href*='/contacto/']:visible, a[href*='wa.me']:visible").count() >= 1
