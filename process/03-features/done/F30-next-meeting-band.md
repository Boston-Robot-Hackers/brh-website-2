# F30 — Feature the next meeting on the home page
**Priority**: Medium
**Date Created:** 2026-12-16
**Done:** yes
**Tasks File Created:** yes
**Tests Written:** yes
**Test Passing:** yes

**Description**:

* The home page shows the next hands-on and main meetings as one line of text above the group photo, which is easy to miss.
* The next main meeting becomes **an airmail row at the top of What's New** instead.

**The airmail row**:

* It's close to the height of the news items below it, and its text lines up with theirs.
* It has cream paper with a crinkled, airmail-striped edge, in both light and dark mode.
* **"Next Meeting" in large red type takes the place of the image.** The date, topic, speaker and a very brief bio follow, then Register, then the talk's image as a postage stamp.
* The topic links to the announcement page. Register uses `registration_url` from `config/site.json`.
* The bio is a new optional field in `content/calendar.yaml`, `speaker_bio`: one short phrase that follows the name after a comma.
* On a phone, "Next Meeting" and the stamp share the top line, with the rest below.

**When something is missing**:

* No topic yet: the date, "Speaker to be announced" and Register, with no link.
* No image: the club's robot logo is the stamp.
* No bio: just the speaker's name.
* No main meeting scheduled: no row.

**Upcoming Meetings rail**:

* It lists **the four soonest meetings other than the one in the airmail row**, so the next hands-on meeting leads it.
* This replaces its 60-day limit, which could leave the rail nearly empty.

**Designs tried first**: a full-width panel, a postcard, and a one-row airmail strip below the photo. None were kept; the strip's branch was deleted on 2026-12-17.

**Posted dates on news lists**:

* What's New stays in posting order, but its rows show the event date, so the list looks shuffled.
* Rows on the home page and `whatsnew.html` show "Posted December 16, 2026" instead, from `published_date`.
* Talk dates are already in the announcement titles. News detail pages don't change.

**Daily rebuild**:

* "Next" is worked out when the site is built, and it's only built on a push to `main`. **A past meeting would stay in the airmail row until the next push.**
* `deploy.yml` gets a daily scheduled run, shortly after midnight Boston time.
* GitHub turns off scheduled runs in public repos after 60 days without a commit, so a long quiet spell would need them turned back on.

**Non-goals**:

* Replacing the QR code with a Join button, or removing the "Home | Community" line. Both were suggested but not decided.
* Changes to the Meetings page, the banner, or how news is ordered.

## How to Demo
**Setup**: `make try`, with at least one upcoming main meeting that has an announcement and image.

**Steps**:

1. Open Home at desktop and phone widths, in light and dark mode.
2. Click Register and the topic in the airmail row.
3. Compare the airmail row with the Upcoming Meetings rail.
4. Look at the dates in What's New, on Home and on `whatsnew.html`.

**Expected output**:

* The airmail row shows the next talk, and both links work.
* The old text line is gone, and no meeting is in both the airmail row and the rail.
* News rows read "Posted ..." and run newest first.

## Process Gate
After creating this feature file and the corresponding task file, **stop and present the plan to the user**. Do not write any code or content until the user gives explicit approval to proceed.
