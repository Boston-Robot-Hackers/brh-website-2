#!/usr/bin/env python3
# discovery — Sitemap and event data for search engines and AI tools
# Author: Pito Salas and Claude Code
# Version: 2
# Created: 2026-12-17
# Updated: 2026-12-17
# Open Source Under MIT license
"""Describes the built site to crawlers.

`build_sitemap` lists every built page, so it must run after all the others.
`announcement_events` turns confirmed talks into schema.org Event data, which
each announcement page embeds as JSON-LD. Hands-on meetings are left out
because the club doesn't publicize them.
"""

from datetime import date
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import quote

from jinja2 import Environment


def page_address(site_url: str, page: PurePosixPath) -> str:
    """A built page's public address; Home is the bare site address."""
    path = "" if page.as_posix() == "index.html" else quote(page.as_posix())
    return f"{site_url}/{path}"


def build_sitemap(jinja_env: Environment, dist_dir: Path, site_url: str):
    """Write sitemap.xml, covering every HTML page in dist_dir, and robots.txt."""
    addresses = sorted(
        page_address(site_url, PurePosixPath(page.relative_to(dist_dir).as_posix()))
        for page in dist_dir.rglob("*.html")
    )
    for name in ("sitemap.xml", "robots.txt"):
        template = jinja_env.get_template(f"pages/{name}")
        text = template.render(addresses=addresses, site_url=site_url)
        (dist_dir / name).write_text(text, encoding="utf-8")
    print(f"Built sitemap.xml with {len(addresses)} pages")


def event_data(event: dict[str, Any], image: str, site: dict) -> dict[str, Any]:
    """One talk as a schema.org Event; `image` is relative to the site root."""
    return {
        "@context": "https://schema.org",
        "@type": "Event",
        "name": event["topic"],
        "description": event["description"],
        "startDate": event["start"].isoformat(),
        "endDate": event["end"].isoformat(),
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {
            "@type": "Place",
            "name": event["location"].split(",")[0],
            "address": event["location"],
        },
        "performer": {"@type": "Person", "name": event["speaker"]},
        "organizer": {
            "@type": "Organization",
            "name": site["title"],
            "url": site["site_url"],
        },
        "image": f"{site['site_url']}/{image or site['default_banner_image']}",
        "url": f"{site['site_url']}/{event['page_path']}",
    }


def free_registration(site: dict) -> dict[str, dict[str, str]]:
    """The Event field saying a talk is free, and where to register."""
    return {
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD",
            "availability": "https://schema.org/InStock",
            "url": site["registration_url"],
        }
    }


def announcement_events(
    events: list[dict[str, Any]], posts: list[dict[str, Any]], site: dict, today: date
) -> dict[str, dict[str, Any]]:
    """Map each announcement's post id to its talk's Event data.

    Only talks dated today or later get the registration link.
    """
    images = {f"news/{post['id']}.html": post["image"] for post in posts}
    return {
        PurePosixPath(event["page_path"]).stem: {
            **event_data(event, images[event["page_path"]], site),
            **(free_registration(site) if event["start"].date() >= today else {}),
        }
        for event in events
        if event["kind"] == "main"
        and event["speaker"]
        and event["topic"]
        and event["page_path"] in images
    }
