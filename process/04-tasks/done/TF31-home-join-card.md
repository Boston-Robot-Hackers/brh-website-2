# TF31 Replace the home page QR code with a Join card for Feature F31
**Date Created:** 2026-12-17

## TF31.0 — Put the form's address and email question in config
**Status**: done

**Description**: In `config/site.json`, replace `signup_url` with `signup_form_url` (the full Google Forms address) and `signup_email_field` (`entry.2045429488`). Have the build require both. Point the signup link in `content/about.md` at the full address.

**Test**: the build raises if either setting is missing, and the About page's link matches `signup_form_url`.

## TF31.1 — Build the Join card
**Status**: done

**Description**: Add `templates/components/join-card.html` and include it in `home-lead.html` in place of the QR block. Remove the join link from `content/home.md`.

**Test**: built Home has a form that goes to `signup_form_url`, with a required, labelled email box named `signup_email_field`. The mission text has no join link.

## TF31.2 — Style the card
**Status**: done

**Description**: Add the card's styles to `css/pages.css`, using the theme's color variables and the existing breakpoints. Adjust the lead row for the intro on the left and the card on the right, stacked on phones. Remove the QR styles.

**Test**: `test_css_theme.py`, `test_css_structure.py` and `test_no_dead_css.py` pass. The look itself is checked in TF31.6.

## TF31.3 — Remove the QR code
**Status**: done

**Description**: Remove `generate_signup_qr` and its call in `build/build.py`. Drop `segno` and `zxing-cpp` from `pyproject.toml`, plus `pillow` if nothing else uses it, and update the lock file.

**Test**: a build produces no `images/signup-qr.png`, and no page refers to it.

## TF31.4 — Update the spec
**Status**: done

**Description**: In `process/02-doc/spec.md`, change "signup link/QR code" to describe the Join card, and note that the email goes straight to Google Forms without being stored.

**Test**: not feasible, text only.

## TF31.5 — Write the feature's tests
**Status**: done

**Description**: Put the tests from TF31.0, TF31.1 and TF31.3 in `tests/test_join_card.py`. Remove `tests/test_signup_qr.py` and the QR check in `tests/test_home_content_preserved.py`.

**Test**: `uv run pytest` passes in full.

## TF31.6 — Check it in a browser
**Status**: done

**Description**: Run the F31 demo at 375px and 1280px, in both themes. Stop before submitting the Google Form.

**Test**: not feasible to automate, so the user signs off.

**Result**: the user signed off on 2026-12-17. The live Google Form showed a test email filled in, after the user removed its first section break.
