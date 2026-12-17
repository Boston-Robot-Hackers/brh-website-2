# TF28 Link previews, one meeting address, no shipped comments for Feature F28
**Date Created:** 2026-11-05

## TF28.0 — Save the before state
**Status**: done

**Description**: Save a build outside `output/`.

**Test**: not feasible, this only saves a reference for TF28.5.

## TF28.1 — Add descriptions and preview tags
**Status**: done

**Description**: Add `description` to `config/site.json`. In `layouts/base.html`, add the description and Open Graph tags, with blocks that the detail templates fill in with their own text and image.

**Test**: every built page has one non-empty description, preview title and full image address, and the image exists in the build. A news page's match its excerpt and image, and a page without an image gets the default. Quotes and line breaks in an excerpt don't break the tag.

## TF28.2 — Move the meeting address to config
**Status**: done

**Description**: Add `meeting_place` (name and link) to `config/site.json` and use it in the three templates. Have the build require it, along with `description`.

**Test**: no template contains the address, built Home and Meetings show it, and a missing setting fails the build.

## TF28.3 — Turn template comments into Jinja comments
**Status**: done

**Description**: Change every `<!-- -->` in `templates/` to `{# #}`.

**Test**: no template contains `<!--`, and every built page starts with `<!DOCTYPE html>`.

## TF28.4 — Write the feature's tests
**Status**: done

**Description**: Put the tests from TF28.1 to TF28.3 in `tests/test_link_previews.py`, and update any existing tests that depend on the old markup.

**Test**: `uv run pytest` passes in full.

## TF28.5 — Compare before and after
**Status**: done

**Description**: Compare every page's HTML with TF28.0, ignoring comments and whitespace.

**Test**: the only differences are the new tags in `<head>`.

## TF28.6 — Check a live preview
**Status**: done

**Description**: After deploying, run the F28 demo.

**Test**: not feasible to automate, so the user signs off.

**Result**: on 2026-12-17 the user pasted the January 14 talk's link into Messages, and the preview worked.
