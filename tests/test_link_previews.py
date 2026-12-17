#!/usr/bin/env python3
# test_link_previews — Tests for page descriptions, preview tags and shared site text
# Author: Pito Salas and Claude Code
# Version: 2
# Created: 2026-12-17
# Updated: 2026-12-17
# Open Source Under MIT license
import json
from html.parser import HTMLParser
from pathlib import Path

import pytest

from build import WebsiteBuilder

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_CONFIG = json.loads((REPO_ROOT / "config" / "site.json").read_text())
SITE_URL = SITE_CONFIG["site_url"]


class MetaTags(HTMLParser):
    """Collects each <meta> tag's unescaped content, by its name or property."""

    def __init__(self, html: str):
        super().__init__()
        self.found: dict[str, list[str]] = {}
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        key = attributes.get("name") or attributes.get("property")
        if tag == "meta" and key:
            self.found.setdefault(key, []).append(attributes["content"])


@pytest.fixture(scope="module")
def built():
    builder = WebsiteBuilder()
    builder.build()
    return builder


@pytest.fixture(scope="module")
def pages(built):
    return {
        page.relative_to(built.dist_dir).as_posix(): page.read_text()
        for page in built.dist_dir.rglob("*.html")
    }


def test_every_page_has_one_of_each_preview_tag(pages):
    assert pages
    for name, html in pages.items():
        found = MetaTags(html).found
        for key in ("description", "og:title", "og:description", "og:image"):
            assert len(found.get(key, [])) == 1, f"{name}: {key}"
            assert found[key][0].strip(), f"{name}: empty {key}"
            assert "None" not in found[key][0], f"{name}: {key}"


def test_every_preview_image_is_a_full_address_of_a_built_file(built, pages):
    for name, html in pages.items():
        image_url = MetaTags(html).found["og:image"][0]
        assert image_url.startswith(f"{SITE_URL}/"), name
        image_path = built.dist_dir / image_url.removeprefix(f"{SITE_URL}/")
        assert image_path.is_file(), f"{name}: {image_url}"


def test_home_uses_the_site_defaults(pages):
    found = MetaTags(pages["index.html"]).found
    assert found["description"] == [SITE_CONFIG["description"]]
    assert found["og:image"] == [f"{SITE_URL}/{SITE_CONFIG['default_banner_image']}"]


def news_tags(post_fields: dict) -> dict[str, list[str]]:
    """The tags of a news page with these fields, rendered by the real template."""
    builder = WebsiteBuilder()
    post = {"id": "talk", "title": "Talk", "content": "", "metadata": {}, **post_fields}
    builder.page_builder.build_detail_pages([post], builder.content_types["news"])
    return MetaTags((builder.dist_dir / "news" / "talk.html").read_text()).found


def test_news_page_uses_its_own_text_and_image():
    found = news_tags({"excerpt": "About robots.", "image": "images/news/bot.png"})
    assert found["og:title"] == [f"Talk - {SITE_CONFIG['title']}"]
    assert found["description"] == found["og:description"] == ["About robots."]
    assert found["og:image"] == [f"{SITE_URL}/images/news/bot.png"]


@pytest.mark.parametrize("empty", ["", None])
def test_news_page_without_text_or_image_uses_the_defaults(empty):
    found = news_tags({"excerpt": empty, "image": empty})
    assert found["description"] == [SITE_CONFIG["description"]]
    assert found["og:image"] == [f"{SITE_URL}/{SITE_CONFIG['default_banner_image']}"]


def test_quotes_markup_and_line_breaks_are_made_safe():
    found = news_tags({"excerpt": '"Wet" <em>robots</em>\n & rain'})
    assert found["description"] == ['"Wet" robots & rain']


def test_long_text_is_shortened():
    description = news_tags({"excerpt": "robot " * 100})["description"][0]
    assert len(description) <= 200
    assert description.endswith("robot...")


@pytest.mark.parametrize("page", ["index.html", "meetings.html"])
def test_meeting_place_comes_from_config(pages, page):
    place = SITE_CONFIG["meeting_place"]
    link = f'<a href="{place["url"]}" target="_blank">{place["name"]}</a>'
    assert link in pages[page]


def test_templates_have_no_address_or_html_comments():
    for template in (REPO_ROOT / "templates").rglob("*.html"):
        text = template.read_text()
        assert "96 Holton" not in text, template
        assert "<!--" not in text, template


def test_every_page_starts_with_the_doctype(pages):
    for name, html in pages.items():
        assert html.lstrip().startswith("<!DOCTYPE html>"), name


@pytest.mark.parametrize("key", ["description", "meeting_place", "registration_url"])
def test_missing_setting_fails_the_build(key):
    builder = WebsiteBuilder()
    del builder.site_config[key]
    with pytest.raises(ValueError, match=key):
        builder.build()
