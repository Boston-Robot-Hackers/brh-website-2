#!/usr/bin/env python3
# conftest — Shared pytest fixtures (temp build output, minimal content tree)
# Author: Pito Salas and Claude Code
# Version: 4
# Created: 2026-09-21
# Updated: 2026-12-17
# Open Source Under MIT license
import pytest
from meeting_fixtures import write_meeting

from build import WebsiteBuilder


@pytest.fixture(scope="session", autouse=True)
def builds_go_to_temp(tmp_path_factory):
    """Give every WebsiteBuilder its own temp output, so tests can't touch the
    real output/. Patches the constructor, so it covers tests that build directly."""
    real_init = WebsiteBuilder.__init__

    def init_with_temp_output(self):
        real_init(self)
        self.dist_dir = tmp_path_factory.mktemp("output")
        self.page_builder.dist_dir = self.dist_dir
        self.asset_manager.dist_dir = self.dist_dir

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(WebsiteBuilder, "__init__", init_with_temp_output)
        yield


@pytest.fixture
def tmp_content_dir(tmp_path):
    """Create a minimal content directory tree with sample markdown files."""
    for d in ["news", "projects", "members"]:
        (tmp_path / d).mkdir()

    (tmp_path / "news" / "2024-03-15-first-post.md").write_text(
        "---\ntitle: First Post\ndate: 2024-03-15\nexcerpt: A short excerpt.\n"
        "highlight: true\n---\nHello **world**.\n"
    )
    (tmp_path / "news" / "2024-01-10-old-post.md").write_text(
        "---\ntitle: Old Post\ndate: 2024-01-10\nexcerpt: Older news.\n"
        "highlight: false\n---\nOld content.\n"
    )
    (tmp_path / "projects" / "robot-arm.md").write_text(
        "---\ntitle: Robot Arm\nstatus: Active\n---\nA robot arm project.\n"
    )
    (tmp_path / "projects" / "aerial-drone.md").write_text(
        "---\ntitle: Aerial Drone\nstatus: Planning\n---\nA drone project.\n"
    )
    (tmp_path / "members" / "alice.md").write_text(
        "---\ntitle: Alice\nrole: Builder\n---\nAlice bio.\n"
    )
    (tmp_path / "members" / "bob.md").write_text(
        "---\ntitle: Bob\nrole: Designer\n---\nBob bio.\n"
    )
    write_meeting(tmp_path, "meeting-future", date="2099-12-31", kind="main")
    write_meeting(tmp_path, "meeting-past", date="2020-01-01", kind="main")
    (tmp_path / "about.md").write_text("---\ntitle: About\n---\nAbout the group.\n")
    return tmp_path
