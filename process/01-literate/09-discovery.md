---
version: "1.0"
generated: "2026-12-17"
---

# discovery — describing the site to crawlers

## Theory of operation

People read the pages. Search engines and AI tools also want to know *which
pages exist* and *what they're about*. `discovery.py` answers both from content
the build already has, so nobody maintains a second copy.

```mermaid
flowchart LR
    Y["calendar.yaml"] --> E["get_calendar_events"]
    E --> I["meetings.ics"]
    E --> A["announcement_events"]
    N["news posts"] --> A
    A --> D["JSON-LD on announcement pages"]
    H["built *.html"] --> S["build_sitemap"]
    S --> M["sitemap.xml + robots.txt"]
```

## The sitemap reads the output, not the input

`build_sitemap` doesn't know about content types. It lists whatever HTML is in
the output folder:

```python
addresses = sorted(
    page_address(site_url, PurePosixPath(page.relative_to(dist_dir).as_posix()))
    for page in dist_dir.rglob("*.html")
)
```

- **A new kind of page is covered automatically**, with no list to update.
- **The cost is ordering**: it has to run after every page is written, so
  `build()` calls it last.
- **Home is the bare address.** `/` and `/index.html` serve the same page, and
  listing both would look like a duplicate.

There are no "last changed" dates. The site is rebuilt daily, so a build date
would claim every page changed every day, and crawlers learn to ignore that.

## Which meetings become events

`announcement_events` is a filter followed by a mapping. A meeting qualifies
only if it's a main meeting with a speaker, a topic and an announcement page:

- **Hands-on meetings are left out on purpose**: the club doesn't publicize
  them.
- **Unconfirmed meetings are left out** because "to be announced" isn't a fact
  worth telling a search engine.

The events come from the same `get_calendar_events` that feeds `meetings.ics`.
That means **the page data and the calendar feed can't disagree**, and the
Boston time zone, with its winter and summer offsets, is handled in one place.

Main meetings are always free, so each talk dated today or later also gets a
zero-price offer with the Eventbrite link. Past talks don't, since nobody can
register for them.

## Safe inside a script tag

The data is embedded in a `<script>` element, where a stray `</script>` in a
description would end the block early. The template uses Jinja's `tojson`, which
escapes `<`, `>` and `&` as `\u003c` and so on, so the text survives unchanged
for any JSON reader.

## Observations and possible improvements

1. **Two speakers count as one person.** "Joel Grimm and Christopher Lai" is
   published as a single name, because `speaker` is plain text in the calendar.
2. **The address has no city or state code.** It's the calendar's text as
   written. A structured address would be more precise.
3. **Cancelled meetings aren't modelled.** Every event says "scheduled". A
   `cancelled` field in the calendar could drive both this and the feed.
