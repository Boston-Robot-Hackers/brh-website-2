#!/usr/bin/env python3
# test_sitemap_and_events — Tests for sitemap.xml, robots.txt and talks' Event data
# Author: Pito Salas and Claude Code
# Version: 2
# Created: 2026-12-17
# Updated: 2026-12-17
# Open Source Under MIT license
import json
import re
from datetime import date, datetime
from xml.etree import ElementTree

import pytest
from content_manager import BOSTON
from discovery import announcement_events

from build import WebsiteBuilder

SITE = {
    "title": "Robot Club",
    "site_url": "https://example.com",
    "default_banner_image": "images/group.jpg",
    "registration_url": "https://tickets.example.com",
}
TODAY = date(2027, 1, 14)
TALK = {
    "kind": "main",
    "topic": "Robots",
    "speaker": "Ada Lovelace",
    "description": "About robots.",
    "location": "Artisans Asylum, 96 Holton Street, Allston",
    "start": datetime(2027, 1, 14, 19, 0, tzinfo=BOSTON),
    "end": datetime(2027, 1, 14, 21, 0, tzinfo=BOSTON),
    "page_path": "news/ada-talk.html",
}
POST = {"id": "ada-talk", "image": "images/news/ada.jpg"}


def event_blocks(html: str) -> list[dict]:
    pattern = r'<script type="application/ld\+json">(.*?)</script>'
    return [json.loads(block) for block in re.findall(pattern, html, re.DOTALL)]


@pytest.fixture(scope="module")
def dist_dir():
    builder = WebsiteBuilder()
    builder.build()
    return builder.dist_dir


def test_sitemap_lists_exactly_the_built_pages(dist_dir):
    site_url = WebsiteBuilder().site_config["site_url"]
    root = ElementTree.parse(dist_dir / "sitemap.xml").getroot()
    listed = [loc.text for loc in root.findall(".//{*}loc")]
    pages = {page.relative_to(dist_dir).as_posix() for page in dist_dir.rglob("*.html")}
    expected = {f"{site_url}/{page}" for page in pages - {"index.html"}}
    assert len(listed) == len(set(listed))
    assert set(listed) == expected | {f"{site_url}/"}


def test_robots_allows_crawling_and_names_the_sitemap(dist_dir):
    site_url = WebsiteBuilder().site_config["site_url"]
    robots = (dist_dir / "robots.txt").read_text()
    assert f"Sitemap: {site_url}/sitemap.xml" in robots
    assert "Disallow" not in robots


def test_confirmed_talk_becomes_an_event():
    event = announcement_events([TALK], [POST], SITE, TODAY)["ada-talk"]
    assert event["@type"] == "Event"
    assert event["name"] == "Robots"
    assert event["performer"]["name"] == "Ada Lovelace"
    assert event["location"]["name"] == "Artisans Asylum"
    assert event["location"]["address"] == TALK["location"]
    assert event["image"] == "https://example.com/images/news/ada.jpg"
    assert event["url"] == "https://example.com/news/ada-talk.html"


def test_event_times_carry_bostons_offset():
    summer = {
        **TALK,
        "start": datetime(2027, 7, 8, 19, 0, tzinfo=BOSTON),
        "end": datetime(2027, 7, 8, 21, 0, tzinfo=BOSTON),
    }
    winter_event = announcement_events([TALK], [POST], SITE, TODAY)["ada-talk"]
    summer_event = announcement_events([summer], [POST], SITE, TODAY)["ada-talk"]
    assert winter_event["startDate"] == "2027-01-14T19:00:00-05:00"
    assert winter_event["endDate"] == "2027-01-14T21:00:00-05:00"
    assert summer_event["startDate"] == "2027-07-08T19:00:00-04:00"


def test_talk_today_or_later_is_free_with_a_registration_link():
    offer = announcement_events([TALK], [POST], SITE, TODAY)["ada-talk"]["offers"]
    assert offer["price"] == "0"
    assert offer["priceCurrency"] == "USD"
    assert offer["url"] == "https://tickets.example.com"


def test_past_talk_has_no_registration_link():
    event = announcement_events([TALK], [POST], SITE, date(2027, 1, 15))["ada-talk"]
    assert "offers" not in event


def test_post_without_an_image_uses_the_default():
    event = announcement_events([TALK], [{**POST, "image": ""}], SITE, TODAY)[
        "ada-talk"
    ]
    assert event["image"] == "https://example.com/images/group.jpg"


@pytest.mark.parametrize(
    "change",
    [
        {"kind": "handson"},
        {"speaker": None},
        {"topic": None},
        {"page_path": "meetings.html#36-meeting"},
    ],
)
def test_other_meetings_get_no_event(change):
    assert announcement_events([{**TALK, **change}], [POST], SITE, TODAY) == {}


def test_real_announcement_page_has_its_event(dist_dir):
    html = (dist_dir / "news" / "31-january-talk-announcement.html").read_text()
    [event] = event_blocks(html)
    assert event["startDate"] == "2027-01-14T19:00:00-05:00"
    assert event["performer"]["name"] == "Tully Foote"


@pytest.mark.parametrize("page", ["32-november-news-update", "6-hands-on-meeting"])
def test_other_news_pages_have_no_event(dist_dir, page):
    assert event_blocks((dist_dir / "news" / f"{page}.html").read_text()) == []


def test_text_cannot_break_out_of_the_block():
    builder = WebsiteBuilder()
    risky = 'Say "hi" </script><b>'
    events = announcement_events([{**TALK, "description": risky}], [POST], SITE, TODAY)
    post = {**POST, "title": "Talk", "content": "", "metadata": {}}
    builder.page_builder.build_detail_pages(
        [post], builder.content_types["news"], events=events
    )
    [event] = event_blocks((builder.dist_dir / "news" / "ada-talk.html").read_text())
    assert event["description"] == risky
