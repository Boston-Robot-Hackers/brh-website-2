---
version: "1.0"
generated: "2026-12-16"
---

# next_meetings — which meetings the home page shows, and where

## What this module does

The home page has two places for upcoming meetings:

- **The airmail row** at the top of What's New features the next talk.
- **The Upcoming Meetings rail** lists what else is coming.

`next_meetings` decides which meeting goes where. It's one pure function: a
list in, two results out. It reads no files, renders nothing, and never looks
at the clock.

```mermaid
flowchart LR
    F["get_future_meetings()<br/>soonest first"] --> S["split_home_meetings"]
    S --> M["next main meeting<br/>or None"] --> R["airmail row"]
    S --> L["up to 4 others"] --> U["Upcoming Meetings rail"]
```

## One pass to find, one to exclude

```python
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
```

- **`next()` on a generator stops at the first match.** The input is already
  sorted, so the first main meeting *is* the soonest one. No `min()` or second
  sort is needed.
- **The `None` default is a real case**, not a guard. With only hands-on
  meetings scheduled, the template leaves the row out.
- **`is not`, rather than comparing dates**, excludes exactly one meeting, even
  if two share a date.

The rail can start with a meeting *earlier* than the featured talk. Hands-on
night usually falls the day before, and it isn't a talk, so it leads the rail.

## A count instead of a window

The rail used to show everything within **60 days**. Taking the next talk out of
that window could leave the rail almost empty, so it now takes a fixed **count**.

| Rule | Busy schedule | Sparse schedule |
|---|---|---|
| Next 60 days | Long list | Possibly nothing |
| Next 4 | Always 4 | Whatever exists |

## "Next" means as of the last build

The site is static, so the split is only as fresh as the last build. Two things
in `deploy.yml` keep it honest:

- **A daily scheduled build**, so a past talk drops out without a push.
- **`TZ: America/New_York`**, because the build servers run on UTC, where "today"
  rolls over in the Boston evening, while a meeting is still going on.

## Observations and possible improvements

1. **The input order is assumed, not checked.** `get_future_meetings` guarantees
   it today. A second caller would need to know that.
2. **On meeting day the talk stays featured until midnight**, even after it
   ends. Comparing times as well as dates would fix that, but only with more
   than one build a day.
3. **The meeting logic is still spread out.** `get_future_meetings` and
   `calendar_sections` could move here, which would also shorten two files that
   are at or over the length guideline.
