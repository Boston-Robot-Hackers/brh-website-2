#!/usr/bin/env python3
# test_page_intros — Home mission text and "Next" line, page intros, default banners
# Author: Pito Salas and Claude Code
# Version: 4
# Created: 2026-11-05
# Updated: 2026-12-16
# Open Source Under MIT license
import pytest
from content_manager import ContentManager

from build import WebsiteBuilder

INTRO_MARKER = 'class="panel page-intro"'
PROJECTS_INTRO = "Get in touch with us if you would like your project highlighted"
DEFAULT_BANNER_PAGES = [
    "about",
    "learn",
    "meetings",
    "members",
    "projects",
    "whatsnew",
]


@pytest.fixture(scope="module")
def built_site(tmp_path_factory):
    """Runs the real build() into a temp directory, so the real output/ survives."""
    builder = WebsiteBuilder()
    builder.dist_dir = tmp_path_factory.mktemp("output")
    builder.asset_manager.dist_dir = builder.dist_dir
    builder.page_builder.dist_dir = builder.dist_dir
    builder.build()
    return builder


def page_html(built_site, page):
    return (built_site.dist_dir / f"{page}.html").read_text()


def test_home_shows_mission_in_the_lead(built_site):
    html = page_html(built_site, "index")
    lead = html.split('class="home-lead__body">')[1].split("home-lead__byline")[0]
    assert "Boston Robot Hackers is a community-driven" in lead


def test_missing_home_text_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        ContentManager(tmp_path).process_single_content_file("home.md")


def test_projects_shows_its_intro(built_site):
    html = page_html(built_site, "projects")
    assert INTRO_MARKER in html
    assert PROJECTS_INTRO in html


@pytest.mark.parametrize(
    "page",
    ["about", "learn", "meetings", "members", "whatsnew", "speaker-tips", "index"],
)
def test_other_pages_have_no_intro_section(built_site, page):
    assert INTRO_MARKER not in page_html(built_site, page)


@pytest.mark.parametrize("page", DEFAULT_BANNER_PAGES)
def test_main_pages_use_the_default_banner(built_site, page):
    image = built_site.site_config["default_banner_image"]
    assert f"url('{image}')" in page_html(built_site, page)


def test_pupper_detail_page_keeps_its_banner_override(built_site):
    html = (built_site.dist_dir / "projects" / "pupper.html").read_text()
    assert "pupper_standing.jpg" in html
