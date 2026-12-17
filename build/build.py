#!/usr/bin/env python3
# build — Modular build script for Boston Robot Hackers website
# Author: Pito Salas and Claude Code
# Version: 14
# Created: 2026-09-21
# Updated: 2026-12-17
# Open Source Under MIT license
"""Split into focused modules for better maintainability."""

import json
import re
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from asset_manager import AssetManager
from content_manager import (
    ContentManager,
    ContentType,
    format_long_date,
    parse_date,
)
from discovery import announcement_events, build_sitemap
from ical_format import fold_ics, ics_text
from jinja2 import Environment, FileSystemLoader
from next_meetings import split_home_meetings
from page_builder import PageBuilder
from rosbot_builder import RosbotSection


class WebsiteBuilder:
    """Main website builder orchestrating all components."""

    def __init__(self):
        # Detect if running from build/ subdirectory or root directory
        current_dir = Path.cwd()
        if current_dir.name == "build":
            self.root_dir = Path("..")
        else:
            self.root_dir = Path(".")

        self.templates_dir = self.root_dir / "templates"
        self.config_dir = self.root_dir / "config"
        self.content_dir = self.root_dir / "content"
        self.dist_dir = self.root_dir / "output"

        # Create dist directory if it doesn't exist
        self.dist_dir.mkdir(exist_ok=True)

        # Load configurations
        self.site_config = self.load_site_config()

        # Set up Jinja2 environment
        template_paths = [str(self.templates_dir)]
        self.jinja_env = Environment(loader=FileSystemLoader(template_paths))

        # Display filter for canonical ISO dates (e.g. 2026-06-11 -> June 11, 2026)
        def format_date(value):
            parsed = parse_date(value)
            return parsed.strftime("%B %d, %Y") if parsed else ""

        self.jinja_env.filters["format_date"] = format_date
        self.jinja_env.filters["long_date"] = format_long_date
        self.jinja_env.filters["ics_text"] = ics_text

        # Initialize managers
        self.content_manager = ContentManager(self.content_dir, self.jinja_env)
        self.page_builder = PageBuilder(self.jinja_env, self.dist_dir, self.site_config)
        self.asset_manager = AssetManager(self.root_dir, self.dist_dir)

        # Define content types
        self.content_types = {
            "news": ContentType(
                "news",
                "news",
                sort_key="published_date",
                reverse=True,
                output_filename="whatsnew.html",
                page_template="pages/whatsnew.html",
                detail_template="details/news-detail.html",
            ),
            "projects": ContentType(
                "projects", "projects", detail_template="details/project-detail.html"
            ),
            "members": ContentType(
                "members",
                "members",
                sort_key="title",
                reverse=False,
                detail_template="details/member-detail.html",
            ),
        }

    def load_site_config(self) -> dict[str, Any]:
        """Load site configuration."""
        config_file = self.config_dir / "site.json"
        if config_file.exists():
            return json.loads(config_file.read_text())
        return {}

    def build_whatsnew(self) -> str:
        """Build the What's New section from markdown files (highlighted only)."""
        posts = self.content_manager.get_all_content(self.content_types["news"])
        highlighted_posts = [
            post for post in posts if post["metadata"].get("highlight", False)
        ]

        news_html = self.page_builder.render_news_cards(highlighted_posts)
        print(
            f"Generated {len(highlighted_posts)} highlighted posts "
            f"from {len(posts)} total"
        )
        return news_html

    def build_index(self):
        """Build the main index.html file."""
        self.require_config("signup_form_url", "signup_email_field")
        news_content = self.build_whatsnew()
        mission_content = self.content_manager.process_single_content_file("home.md")
        next_main, rail_meetings = split_home_meetings(
            self.content_manager.get_future_meetings()
        )

        projects = self.content_manager.get_all_content(self.content_types["projects"])
        projects_content = self.page_builder.render_project_cards_for_home(projects)

        meetings_content = self.page_builder.render_upcoming_meetings_calendar(
            rail_meetings
        )
        next_meeting = self.page_builder.calendar_card(next_main) if next_main else None

        output_file = self.page_builder.build_page(
            "pages/index.html",
            "index.html",
            news_content=news_content,
            mission_content=mission_content,
            next_meeting=next_meeting,
            projects_content=projects_content,
            meetings_content=meetings_content,
        )

        print(f"Generated {output_file}")

    def build_news_page(self):
        """Build the whatsnew.html page and every news detail page."""
        posts = self.content_manager.get_all_content(self.content_types["news"])

        # Derive each announcement's report link from its meeting's own fields.
        meetings = self.content_manager.load_meetings()
        related_reports = self.page_builder.build_related_reports_map(meetings)

        self.page_builder.build_detail_pages(
            posts,
            self.content_types["news"],
            related_reports=related_reports,
            events=announcement_events(
                self.calendar_events(), posts, self.site_config, date.today()
            ),
        )

        news_content = self.page_builder.render_compact_news_cards(posts)

        self.page_builder.build_page(
            "pages/whatsnew.html",
            "whatsnew.html",
            news_content=news_content,
            **self.page_builder.resolve_banner({}),
        )

        print(f"Built whatsnew.html with {len(posts)} posts")

    def build_projects_page(self):
        """Build the projects.html page."""
        projects = self.content_manager.get_all_content(self.content_types["projects"])
        members = self.content_manager.get_all_content(self.content_types["members"])
        members_map = {}
        for member in members:
            for slug in member["metadata"].get("projects", []):
                members_map.setdefault(slug, []).append(
                    {
                        "id": member["id"],
                        "name": member["title"],
                        "url": f"../members/{member['id']}.html",
                    }
                )
        self.page_builder.build_detail_pages(
            projects, self.content_types["projects"], members_map=members_map
        )

        projects_content = self.page_builder.render_projects_content(projects)

        self.page_builder.build_page(
            "pages/projects.html",
            "projects.html",
            projects_content=projects_content,
            **self.page_builder.resolve_banner({}),
        )

        print(f"Built projects.html with {len(projects)} projects")

    def build_members_page(self):
        """Build the members.html page."""
        members = self.content_manager.get_all_content(self.content_types["members"])
        projects = self.content_manager.get_all_content(self.content_types["projects"])
        projects_map_detail = {
            p["id"]: {"title": p["title"], "url": f"../projects/{p['id']}.html"}
            for p in projects
        }
        projects_map_listing = {
            p["id"]: {"title": p["title"], "url": f"projects/{p['id']}.html"}
            for p in projects
        }
        self.page_builder.build_detail_pages(
            members, self.content_types["members"], projects_map=projects_map_detail
        )

        members_content = self.page_builder.render_member_cards(
            members, projects_map=projects_map_listing
        )

        self.page_builder.build_page(
            "pages/members.html",
            "members.html",
            members_content=members_content,
            valid_hashtags=sorted(self.content_manager.valid_hashtags),
            **self.page_builder.resolve_banner({}),
        )

        print(f"Built members.html with {len(members)} members")

    def build_about_page(self):
        """Build the about.html page."""
        about_content = self.content_manager.process_single_content_file("about.md")

        self.page_builder.build_page(
            "pages/about.html",
            "about.html",
            about_content=about_content,
            **self.page_builder.resolve_banner({}),
        )

        print("Built about.html")

    def build_content_pages(self):
        """Build each content/pages/<slug>.md as a standalone <slug>.html page."""
        pages_dir = self.content_manager.content_dir / "pages"
        for page_file in sorted(pages_dir.glob("*.md")):
            page = self.content_manager.process_markdown_file(page_file)
            if not page["metadata"].get("title"):
                raise ValueError(f"{page_file}: missing required 'title'")
            self.page_builder.build_page(
                "pages/content-page.html",
                f"{page_file.stem}.html",
                page_title=page["title"],
                page_content=page["content"],
                **self.page_builder.resolve_banner(page["metadata"]),
            )
            print(f"Built {page_file.stem}.html")

    def parse_learn_sections(  # noqa: PLR0912 - pre-existing complexity, tracked, not touched this session
        self, text: str
    ) -> list:
        """Parse learn.md into structured sections for card rendering."""
        icons = {
            "Getting Started": "bi-rocket-takeoff",
            "Programming": "bi-code-slash",
            "Hardware": "bi-cpu",
            "Computer Vision": "bi-eye",
            "Motion Planning": "bi-map",
            "AI": "bi-stars",
            "Academic": "bi-journal-text",
            "Community": "bi-people-fill",
        }
        sections = []
        for raw in re.split(r"\n---\n", text):
            raw = raw.strip()
            if not raw:
                continue
            title = intro = ""
            links = []
            for line in raw.split("\n"):
                if line.startswith("## "):
                    title = line[3:].strip()
                elif line.startswith("- "):
                    m = re.match(r"- \[([^\]]+)\]\(([^)]+)\)\s*[—–-]+\s*(.*)", line)
                    if m:
                        links.append(
                            {"text": m.group(1), "url": m.group(2), "desc": m.group(3)}
                        )
                    else:
                        m2 = re.match(r"- \[([^\]]+)\]\(([^)]+)\)", line)
                        if m2:
                            links.append(
                                {"text": m2.group(1), "url": m2.group(2), "desc": ""}
                            )
                elif line and not line.startswith("#"):
                    intro = (intro + " " + line).strip()
            if title:
                icon = next(
                    (v for k, v in icons.items() if k.lower() in title.lower()),
                    "bi-bookmark",
                )
                sections.append(
                    {"title": title, "intro": intro, "links": links, "icon": icon}
                )
        return sections

    def build_learn_page(self):
        """Build the learn.html page."""
        raw_text = (self.content_dir / "learn.md").read_text()
        # Strip frontmatter
        raw_text = re.sub(r"^---.*?---\s*", "", raw_text, flags=re.DOTALL)
        sections = self.parse_learn_sections(raw_text)

        self.page_builder.build_page(
            "pages/learn.html",
            "learn.html",
            learn_sections=sections,
            **self.page_builder.resolve_banner({}),
        )

        print(f"Built learn.html with {len(sections)} sections")

    def build_meetings_page(self, today: date):
        """Build meetings.html, the card grid of main meetings."""
        meetings = self.content_manager.load_meetings()

        self.page_builder.build_page(
            "pages/meetings.html",
            "meetings.html",
            **self.page_builder.calendar_sections(meetings, today),
            **self.page_builder.resolve_banner({}),
        )

        print(f"Built meetings.html with {len(meetings)} meetings")

    def require_config(self, *keys: str):
        """Raise if any of these config/site.json keys is missing or empty."""
        for key in keys:
            if not self.site_config.get(key):
                raise ValueError(f"config/site.json is missing {key!r}")

    def calendar_events(self) -> list[dict]:
        """Every meeting as a calendar event, with the configured duration."""
        self.require_config("title", "site_url", "meeting_duration_minutes")
        minutes = self.site_config["meeting_duration_minutes"]
        if not isinstance(minutes, int) or minutes <= 0:
            raise ValueError(
                f"meeting_duration_minutes must be a positive integer, got {minutes!r}"
            )
        return self.content_manager.get_calendar_events(timedelta(minutes=minutes))

    def build_ical_feed(self, stamp: datetime):
        """Build meetings.ics, an RFC 5545 feed of all meetings for subscribing."""
        events = self.calendar_events()
        template = self.jinja_env.get_template("pages/meetings.ics")
        text = template.render(site=self.site_config, events=events, stamp=stamp)
        # Bytes, so CRLF line endings survive on every platform.
        (self.dist_dir / "meetings.ics").write_bytes(fold_ics(text).encode("utf-8"))
        print(f"Built meetings.ics with {len(events)} events")

    def build_upcoming_talks(self, today: date):
        """Build upcoming-talks.txt, a plain-text meeting list to paste into emails."""
        self.require_config("site_url")
        meetings = self.content_manager.get_upcoming_meetings(today)
        template = self.jinja_env.get_template("pages/upcoming-talks.txt")
        text = template.render(
            site=self.site_config, meetings=meetings, generated=today
        )
        # BOM, so browsers read UTF-8 (em dashes) even when a server's
        # text/plain header omits the charset.
        (self.dist_dir / "upcoming-talks.txt").write_text(text, encoding="utf-8-sig")
        print(f"Built upcoming-talks.txt with {len(meetings)} meetings")

    def build(self):
        """Main build function."""
        print("Building Boston Robot Hackers website...")
        print("Using modular design")

        # Every page uses these, and Jinja would render a missing one as nothing
        self.require_config(
            "site_url",
            "description",
            "default_banner_image",
            "meeting_place",
            "registration_url",
        )

        # Clean output directory for fresh build
        self.asset_manager.clean_output_directory()

        # Copy static assets
        self.asset_manager.copy_assets()
        self.asset_manager.copy_css_files()

        # Generate syntax highlighting CSS
        self.asset_manager.generate_pygments_css("default")

        # Build pages
        self.build_index()
        self.build_news_page()
        self.build_projects_page()
        self.build_members_page()
        self.build_meetings_page(date.today())
        self.build_about_page()
        self.build_content_pages()
        RosbotSection(self.content_manager, self.page_builder).build()
        self.build_learn_page()
        self.build_upcoming_talks(date.today())
        self.build_ical_feed(datetime.now(UTC))
        build_sitemap(self.jinja_env, self.dist_dir, self.site_config["site_url"])

        print("Build complete!")


def main():
    """Main entry point."""
    builder = WebsiteBuilder()
    builder.build()


if __name__ == "__main__":
    main()
