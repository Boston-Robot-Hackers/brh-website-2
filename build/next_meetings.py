#!/usr/bin/env python3
# next_meetings — Splits upcoming meetings between the home page's two lists
# Author: Pito Salas and Claude Code
# Version: 2
# Created: 2026-12-16
# Updated: 2026-12-16
# Open Source Under MIT license
"""Decides which upcoming meetings the home page shows, and where.

The next main meeting leads What's New. The Upcoming Meetings rail lists the
soonest of the rest, so no meeting appears in both.
"""

from typing import Any

RAIL_MEETING_COUNT = 4


def split_home_meetings(
    future_meetings: list[dict[str, Any]],
) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    """Return (next main meeting or None, rail), given meetings soonest first."""
    next_main = next(
        (
            meeting
            for meeting in future_meetings
            if meeting["metadata"]["kind"] == "main"
        ),
        None,
    )
    rest = [meeting for meeting in future_meetings if meeting is not next_main]
    return next_main, rest[:RAIL_MEETING_COUNT]
