import pytest

from framework.http_client import get, get_absolute
from framework.link_helpers import extract_internal_links
from framework.seo_helpers import parse_html


def article_urls():
    return [url for url in extract_internal_links(parse_html(get("/es/noticias/").text)) if "/noticias/" in url][1:6]


@pytest.mark.content
def test_news_page_contains_articles() -> None:
    assert article_urls()


@pytest.mark.content
def test_news_article_contains_date_or_source_when_present() -> None:
    for url in article_urls():
        soup = parse_html(get_absolute(url).text)
        assert soup.select("time, [class*='date'], [class*='source']") or any(word in soup.get_text(" ").lower() for word in ("fuente", "actualizado"))


@pytest.mark.content
def test_news_article_contains_related_service_link_when_present() -> None:
    for url in article_urls():
        assert any("/es/" in link and "/noticias/" not in link for link in extract_internal_links(parse_html(get_absolute(url).text)))
