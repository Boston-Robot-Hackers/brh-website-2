# TF32 Sitemap and event data for Feature F32
**Date Created:** 2026-12-17

## TF32.0 — Build the sitemap and robots.txt
**Status**: done

**Description**: After all pages are built, write `sitemap.xml` from the HTML files in the output, and `robots.txt` pointing to it. Put this in a new module, since `build/build.py` is already over the 300-line guideline.

**Test**: the sitemap is valid XML and lists exactly the built pages, as full addresses. Home is the plain site address. `robots.txt` names the sitemap.

## TF32.1 — Work out each announcement's event
**Status**: done

**Description**: Map announcement pages to their meeting's event data, from `get_calendar_events`. Leave out hands-on meetings, and meetings without a speaker, topic or announcement page.

**Test**: a confirmed talk is included with the right start and end in Boston time, in winter and summer. Hands-on and unconfirmed meetings are left out.

## TF32.2 — Add the event data to announcement pages
**Status**: done

**Description**: Add the JSON-LD block to the news detail page when the post has an event.

**Test**: the January 14 page has one valid JSON block with the expected name, date, place and speaker. An ordinary news post has none. Text containing quotes or `</script>` can't break the block.

## TF32.3 — Write the feature's tests
**Status**: done

**Description**: Put the tests from TF32.0 to TF32.2 in `tests/test_sitemap_and_events.py`.

**Test**: `uv run pytest` passes in full.

## TF32.4 — Check it on the live site
**Status**: done

**Description**: After deploying, run the F32 demo.

**Test**: not feasible to automate, so the user signs off.

**Result**: on 2026-12-17 all 69 sitemap addresses opened on the live site. The user ran Google's Rich Results Test, which reported only the optional `offers` field as missing.
