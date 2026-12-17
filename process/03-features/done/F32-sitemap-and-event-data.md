# F32 — Sitemap and event data for search engines and AI tools
**Priority**: Medium
**Date Created:** 2026-12-17
**Done:** yes
**Tasks File Created:** yes
**Tests Written:** yes
**Test Passing:** yes

**Description**:

* Search engines and AI tools can read the site, but nothing lists its pages for them or tells them which pages are events.
* Both additions are generated at build time from existing content, so there's **nothing extra to maintain**. Pages look the same.

**Sitemap**:

* `sitemap.xml` lists the full address of every built page, with Home as the plain site address.
* `robots.txt` says everything may be crawled and points to the sitemap.
* It has no "last changed" dates. Every page is rebuilt daily, so the build can't tell when one really changed.

**Event data**:

* Each main meeting's announcement page gets hidden schema.org `Event` data (JSON-LD): name, start and end, place, speaker, description, image and organizer.
* It comes from `content/calendar.yaml`, through the same code that builds the calendar feed, so the two can't disagree.
* **Only main meetings with a confirmed speaker, topic and announcement page get it.** Past ones keep theirs.
* **Hands-on meetings don't get it**, because `upcoming-talks.txt` marks them "Don't publicize."

**Non-goals**:

* `llms.txt`, since there's little evidence that AI tools use it.
* Ticket or price details. Registration stays on Eventbrite.
* Rewriting the 28 images described only as "Sample image", which is a content job.
* Changing what `upcoming-talks.txt` says about hands-on meetings.

## How to Demo
**Setup**: the site is deployed, since the checking tools need a public address.

**Steps**:

1. Open `bostonrobothackers.com/sitemap.xml` and `bostonrobothackers.com/robots.txt`.
2. Run the January 14 announcement page through Google's Rich Results Test.
3. Optionally, submit the sitemap in Google Search Console.

**Expected output**:

* The sitemap lists every page, and `robots.txt` points to it.
* Google's test finds one valid event, on January 14, 2027 at 7:00pm Boston time, with Tully Foote.

## Process Gate
After creating this feature file and the corresponding task file, **stop and present the plan to the user**. Do not write any code or content until the user gives explicit approval to proceed.
