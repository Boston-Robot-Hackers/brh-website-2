# TF30 Feature the next meeting on the home page for Feature F30
**Date Created:** 2026-12-16

## TF30.0 — Pick the meetings for Home
**Status**: done

**Description**: Split the upcoming meetings into the next main meeting and the rail's list. Reuse `calendar_card` for the image and blurb. Put this in a new module, since `build/page_builder.py` is already over the 300-line guideline.

**Test**: the next main meeting is picked whichever kind comes first, a meeting dated today still counts, and a missing main meeting or an empty schedule is handled.

## TF30.1 — Build the airmail row
**Status**: done

**Description**: Add `components/next-meeting.html` and include it at the top of What's New on Home. Add the optional `speaker_bio` field to `content/calendar.yaml`. Remove the old line: `next_meetings`, `format_future_meetings_section`, `components/upcoming-meetings-next.html` and the `<hr/>` above it.

**Test**: built Home has the topic, speaker, bio, date and both links, and each missing-data case in F30 renders as described.

## TF30.2 — Style the airmail row
**Status**: done

**Description**: Add the styles to `css/pages.css` with its paper colors in `css/base.css`, and a stacked phone layout.

**Test**: `test_css_theme.py`, `test_css_structure.py` and `test_no_dead_css.py` pass. The look itself is checked in TF30.7.

## TF30.3 — Stop the rail repeating the next talk
**Status**: done

**Description**: Have the Upcoming Meetings rail list the four soonest other meetings, in place of the 60-day limit.

**Test**: no meeting is in both, the rail has at most four, and it isn't empty while later meetings are scheduled.

## TF30.4 — Show posted dates on news lists
**Status**: done

**Description**: Show "Posted" and `published_date` in `cards/news-card.html` and `cards/compact-news-card.html`.

**Test**: a post whose event date and posted date differ shows the posted one on Home and `whatsnew.html`, and its detail page is unchanged.

## TF30.5 — Rebuild the site daily
**Status**: done

**Description**: Add a daily `schedule` to `.github/workflows/deploy.yml`, shortly after midnight Boston time. Set the build's timezone to `America/New_York`, so "today" is right.

**Test**: not feasible locally. After the push, confirm that a manual run succeeds, then that the first scheduled run does.

**Result**: the first scheduled run succeeded on 2026-12-17 (run 50044933267). No manual run was made, since the scheduled one covers it.

## TF30.6 — Finish the feature's tests
**Status**: done

**Description**: Put the tests from TF30.0 to TF30.4 in `tests/test_next_meeting.py`, using fixed dates. Update or remove the existing tests for the old line and the 60-day limit in `test_content_manager.py`, `test_page_builder.py` and `test_page_intros.py`.

**Test**: `uv run pytest` passes in full.

## TF30.7 — Check it in a browser
**Status**: done

**Description**: Run the F30 demo at 375px and 1280px, in both themes.

**Test**: not feasible to automate, so the user signs off.
