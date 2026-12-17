#!/usr/bin/env python3
# test_join_card — Tests the home page Join card and the signup form it opens
# Author: Pito Salas and Claude Code
# Version: 1
# Created: 2026-12-17
# Updated: 2026-12-17
# Open Source Under MIT license
import json
import re
from pathlib import Path

import pytest

from build import WebsiteBuilder

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_CONFIG = json.loads((REPO_ROOT / "config" / "site.json").read_text())
SIGNUP_FORM_URL = SITE_CONFIG["signup_form_url"]


@pytest.fixture(scope="module")
def built_site(tmp_path_factory):
    """Runs the real build() into a temp directory, so the real output/ survives."""
    builder = WebsiteBuilder()
    builder.dist_dir = tmp_path_factory.mktemp("output")
    builder.asset_manager.dist_dir = builder.dist_dir
    builder.page_builder.dist_dir = builder.dist_dir
    builder.build()
    return builder.dist_dir


@pytest.fixture(scope="module")
def join_card(built_site):
    html = (built_site / "index.html").read_text()
    cards = re.findall(r'<aside class="join-card">.*?</aside>', html, re.DOTALL)
    assert len(cards) == 1
    return cards[0]


def test_card_opens_the_signup_form(join_card):
    assert f'<form action="{SIGNUP_FORM_URL}"' in join_card
    assert 'name="usp" value="pp_url"' in join_card


def test_email_box_fills_the_forms_email_question(join_card):
    email_box = re.search(r'<input type="email"[^>]*>', join_card).group()
    assert f'name="{SITE_CONFIG["signup_email_field"]}"' in email_box
    assert " required" in email_box
    assert 'aria-label="Your email"' in email_box


def test_form_url_can_be_prefilled():
    """Google's short forms.gle links can't be relied on to carry answers."""
    assert re.fullmatch(
        r"https://docs\.google\.com/forms/d/e/[\w-]+/viewform", SIGNUP_FORM_URL
    )


def test_about_page_links_to_the_same_form(built_site):
    assert f'href="{SIGNUP_FORM_URL}"' in (built_site / "about.html").read_text()


def test_mission_text_has_no_join_link(built_site):
    html = (built_site / "index.html").read_text()
    mission = html.split('class="home-lead__body">')[1].split("</div>")[0]
    assert "<a " not in mission


def test_qr_code_is_gone(built_site):
    assert not (built_site / "images" / "signup-qr.png").exists()
    pages = built_site.rglob("*.html")
    assert not [page.name for page in pages if "signup-qr" in page.read_text()]


@pytest.mark.parametrize("key", ["signup_form_url", "signup_email_field"])
def test_missing_signup_setting_raises(key):
    builder = WebsiteBuilder()
    del builder.site_config[key]
    with pytest.raises(ValueError, match=key):
        builder.build_index()
