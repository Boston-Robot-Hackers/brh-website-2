# F28 — Link previews, one meeting address, no shipped comments
**Priority**: Medium
**Date Created:** 2026-11-05
**Done:** yes
**Tasks File Created:** yes
**Tests Written:** yes
**Test Passing:** yes

**Description**:

* This began as "Tidy the templates", a list of problems from the 2026-11-05 HTML and CSS audit. **The user approved cutting it down on 2026-12-17** to the parts with a real benefit.
* Pages look exactly the same.

**Link previews**:

* No page had a description or preview image, so links shared in Slack, LinkedIn or a text showed little, and search engines had to pick their own summary.
* Every page gets a description, plus a preview title and image (Open Graph tags).
* News and project pages use their own excerpt and image. ROSbot session and resource pages use their summary, and member pages use the member's name and photo.
* Everything else, and any page missing one of these, uses a new `description` in `config/site.json` and the default banner photo.
* **The default description is the first sentence of Home's mission.**

**The meeting address in config**:

* "Artisans Asylum, 96 Holton Street, Allston" and its link were typed into `home-lead.html`, `index.html` and `meetings.html`.
* They move to `meeting_place` in `config/site.json`.
* The address in `content/calendar.yaml` and in news posts stays, since that's content.

**Template comments**:

* 32 templates used `<!-- -->` comments, so up to 43 shipped in a page, some before `<!DOCTYPE html>`.
* They become `{# #}` Jinja comments, which never reach the page.

**Dropped from the original plan**, to revisit only if they get in the way:

* Sharing the repeated parts of the detail templates.
* One `root` path in place of the `is_detail_page` expressions.
* Moving the member card logic into Python.
* Using one `h1` per page. 62 of 69 pages have two.

**Non-goals**:

* No visual changes, and no changes to content files.

## How to Demo
**Setup**: the site is deployed, since preview tools need a public address.

**Steps**:

1. Paste the January 14 talk's link into Slack, Messages or LinkedIn.
2. Do the same with the home page.
3. View the source of Home.

**Expected output**:

* The talk's preview shows its title, its excerpt and Tully Foote's photo.
* Home's preview shows the club's description and group photo.
* The page source has no template comments.

## Process Gate
After creating this feature file and the corresponding task file, **stop and present the plan to the user**. Do not write any code or content until the user gives explicit approval to proceed.
