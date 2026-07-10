import pytest

from framework.http_client import get, get_absolute
from framework.link_helpers import extract_internal_links
from framework.seo_helpers import get_h1_tags, get_title, parse_html
from framework.urls import NEWS_INDEX_PAGES


@pytest.mark.functionality
@pytest.mark.parametrize("path", NEWS_INDEX_PAGES)
def test_news_page_status_code_returns_200(path) -> None:
    assert get(path).status_code == 200


@pytest.mark.functionality
@pytest.mark.parametrize("path", NEWS_INDEX_PAGES)
def test_news_page_contains_news_cards_or_articles(path) -> None:
    soup = parse_html(get(path).text)
    assert soup.select("article, .news-card, [class*='article']") or len(extract_internal_links(soup)) >= 3


@pytest.mark.functionality
def test_news_article_links_return_200() -> None:
    soup = parse_html(get(NEWS_INDEX_PAGES[0]).text)
    for url in [u for u in extract_internal_links(soup) if "/noticias/" in u][1:10]:
        assert get_absolute(url).status_code == 200


@pytest.mark.functionality
def test_news_article_pages_have_title_and_h1() -> None:
    soup = parse_html(get(NEWS_INDEX_PAGES[0]).text)
    for url in [u for u in extract_internal_links(soup) if "/noticias/" in u][1:5]:
        article = parse_html(get_absolute(url).text)
        assert get_title(article) and get_h1_tags(article)
