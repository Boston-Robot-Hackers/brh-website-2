#!/usr/bin/env python3
# test_next_meeting — Home page next-talk row, meetings rail and news posted dates
# Author: Pito Salas and Claude Code
# Version: 1
# Created: 2026-12-16
# Updated: 2026-12-16
# Open Source Under MIT license
import re
from datetime import date

import frontmatter
import pytest
from content_manager import ContentManager
from meeting_fixtures import write_meeting
from next_meetings import RAIL_MEETING_COUNT, split_home_meetings

from build import WebsiteBuilder

REGISTER_LINK = 'class="btn-solid next-meeting__register">Register</a>'


def meeting(kind, iso_date, **fields):
    return {
        "id": f"{kind}-{iso_date}",
        "date_obj": date.fromisoformat(iso_date),
        "metadata": {"kind": kind, "time": "7:00pm", "text": "Text.", **fields},
    }


def ids(meetings):
    return [item["id"] for item in meetings]


@pytest.fixture(scope="module")
def builder(tmp_path_factory):
    """A builder that writes to a temp directory, so the real output/ survives."""
    site = WebsiteBuilder()
    site.dist_dir = tmp_path_factory.mktemp("output")
    site.page_builder.dist_dir = site.dist_dir
    return site


@pytest.fixture
def home_html(builder, monkeypatch):
    """Returns a function that builds Home from the given upcoming meetings."""

    def build_home(*meetings):
        monkeypatch.setattr(
            builder.content_manager, "get_future_meetings", lambda: list(meetings)
        )
        builder.build_index()
        return (builder.dist_dir / "index.html").read_text()

    return build_home


def row_of(html):
    match = re.search(r'<article class="next-meeting".*?</article>', html, re.DOTALL)
    return match.group() if match else ""


def rail_of(html):
    return html.split('class="upcoming-meetings-calendar"')[1].split("</aside>")[0]


TALK = meeting(
    "main",
    "2027-01-14",
    topic="Intrinsic Core",
    speaker="Tully Foote",
    speaker_bio="Open Source Lead.",
    announcement="31-january-talk-announcement.md",
)
HANDSON = meeting("handson", "2027-01-13", announcement="6-hands-on-meeting.md")


class TestSplitHomeMeetings:
    @pytest.mark.parametrize("order", [[HANDSON, TALK], [TALK, HANDSON]])
    def test_picks_the_main_meeting_in_either_order(self, order):
        assert split_home_meetings(order) == (TALK, [HANDSON])

    def test_no_main_meeting(self):
        assert split_home_meetings([HANDSON]) == (None, [HANDSON])

    def test_no_meetings(self):
        assert split_home_meetings([]) == (None, [])

    def test_rail_is_the_four_soonest_others(self):
        later = [meeting("main", f"2027-0{month}-11") for month in range(2, 8)]
        _, rail = split_home_meetings([HANDSON, TALK, *later])
        assert ids(rail) == ids([HANDSON, *later])[:RAIL_MEETING_COUNT]


def test_meeting_dated_today_still_counts(tmp_path):
    write_meeting(tmp_path, "yesterday", date="2027-01-13", kind="main")
    write_meeting(tmp_path, "today", date="2027-01-14", kind="main")
    future = ContentManager(tmp_path).get_future_meetings(date(2027, 1, 14))
    next_main, _ = split_home_meetings(future)
    assert next_main["id"] == "today"


class TestNextMeetingRow:
    def test_shows_the_talk(self, home_html, builder):
        row = row_of(home_html(HANDSON, TALK))
        assert "Thursday, January 14 &middot; 7:00pm" in row
        details = '<a href="news/31-january-talk-announcement.html">Intrinsic Core</a>'
        assert details in row
        assert "<strong>Tully Foote</strong>, Open Source Lead." in row
        assert 'src="images/news/tully-foote.jpg"' in row
        assert builder.site_config["registration_url"] in row
        assert REGISTER_LINK in row

    def test_leads_the_news_list(self, home_html):
        html = home_html(HANDSON, TALK)
        row_at = html.index('class="next-meeting"')
        assert html.index('class="home-grid__river"') < row_at
        assert row_at < html.index('class="story-row"')

    def test_speaker_without_a_bio(self, home_html):
        row = row_of(home_html(meeting("main", "2027-03-11", speaker="Ada")))
        assert "<strong>Ada</strong></p>" in row
        assert "Topic to be announced" in row

    def test_talk_without_a_topic_or_speaker(self, home_html):
        row = row_of(home_html(meeting("main", "2027-03-11")))
        assert "Speaker to be announced" in row
        assert REGISTER_LINK in row
        assert 'href="news/' not in row
        assert 'src="images/robot-logo.png"' in row

    def test_no_main_meeting_means_no_row(self, home_html):
        assert row_of(home_html(HANDSON)) == ""


class TestRail:
    def test_does_not_repeat_the_next_talk(self, home_html):
        rail = rail_of(home_html(HANDSON, TALK))
        assert "Jan 13, 2027" in rail
        assert "Jan 14, 2027" not in rail

    def test_lists_meetings_far_in_the_future(self, home_html):
        html = home_html(TALK, meeting("main", "2027-12-09"))
        assert "Dec 09, 2027" in rail_of(html)

    def test_says_so_when_nothing_else_is_scheduled(self, home_html):
        rail = rail_of(home_html(TALK))
        assert "No more meetings scheduled yet" in rail
        assert "view all meetings" in rail


class TestPostedDates:
    def test_news_rows_show_the_posted_date(self, home_html, builder):
        builder.build_news_page()
        whatsnew = (builder.dist_dir / "whatsnew.html").read_text()
        for html in [home_html(), whatsnew]:
            row = html.split("31-january-talk-announcement.html")[0][-200:]
            assert "Posted November 05, 2026" in row

    def test_detail_page_keeps_the_event_date(self, builder):
        builder.build_news_page()
        detail = builder.dist_dir / "news" / "31-january-talk-announcement.html"
        assert "January 14, 2027" in detail.read_text()
        assert "Posted" not in detail.read_text()

    def test_every_news_post_has_a_posted_date(self, builder):
        for path in (builder.content_dir / "news").glob("[!_]*.md"):
            assert frontmatter.load(path).get("published_date"), path
