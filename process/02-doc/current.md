# Current

## Open

**Reminder: clean up after abandoned F10 (pupper subdomain)**. Two external
leftovers need manual cleanup (design record in
`process/03-features/deferred/F10-pupper-subdomain-redirect.md`):

* Delete (or archive) the GitHub repo `Boston-Robot-Hackers/brh-pupper-redirect`.
* In Namecheap Advanced DNS for `bostonrobothackers.com`, delete the
  `pupper` CNAME record (→ `boston-robot-hackers.github.io.`).

**Meeting reports**: Nov 12 (Yun Chang) and Dec 10 (Joe Jones) have no `report`
in `content/calendar.yaml`. Add one to each if a report gets written.

**Jan 14 announcement**: Tully Foote on Intrinsic Core.
`content/news/31-january-talk-announcement.md` is published with Tully's
headshot. Its lightning talks are still TBD.

**Feb 11 and Apr 8 announcements**: Nikhil Rai (real-time operating systems)
and Bruce Blumberg ("Topics in Robotics"), in
`content/news/34-february-talk-announcement.md` and
`content/news/35-april-talk-announcement.md`. Both still need:

* A headshot. Nikhil's page uses a car dashboard photo
  (`images/news/qnx-dashboard.jpeg`), and Bruce's has no image at all.
* A talk description, in place of "More details about this talk to come."
* Lightning talks, now TBD.

**Speaker to confirm**: the main meeting on 2027-03-11 has no speaker yet, so
it shows the "Speaker and topic to be announced." default, and "TBD" in
`upcoming-talks.txt`.

* When a speaker is confirmed, edit that entry in `content/calendar.yaml`:
  add `speaker`, `topic`, `text`, and `announcement`. Once both `speaker`
  and `topic` are set, `upcoming-talks.txt` names them and `meetings.ics`
  gets a named event.
* Also add `speaker_bio`, a short phrase that follows the speaker's name in the
  airmail row on Home.
* Main meetings are always on the second Thursday of the month.

**F28, link previews**: built, with tests passing. It was cut down from "tidy
templates" on 2026-12-17. It's live, and stays in
`notdone/` until TF28.6: paste a talk's link into Slack or Messages and check
the preview.

**F32, sitemap and event data**: built, with tests passing. It stays in
`notdone/` until TF32.4: once it's deployed, run the January 14 page through
Google's Rich Results Test.

**Very large images**: `images/projects/dome.png` is 18 MB and
`roombacreate.png` is 6 MB. They load slowly, and some apps may skip them in
link previews.

**New meeting photos not used yet**: commit `d06516b` added 9 photos and 3
videos to `images/meetings/`, probably for a Dec 10 report. No page uses them.

**Signup form** (in Google Forms, for the user): fix "they are all are passionate
robotics" in the welcome text, and consider making location, "Tell us something
about you" and "What is your interest" optional.

**Open features (none started)**: F12 (build as a real package), F13 (unify
CI/local build invocation), F14 (reduce page-builder boilerplate), F15
(remove inline styles), F16 (robust root-dir detection). None has a task
file yet.

**HTML and CSS cleanup**: what remains from the 2026-11-05 audit:

* Replace inline image styles in content files. F15 is out of date and should be
  rewritten around this. It also removes the `!important` F24 added.

**ROSbot session content**: session 1 still has an "Install with xxxx"
placeholder. Session 3's "By the next meeting" names no tutorial steps yet,
and sessions 2 and 3 have empty Notes sections.

**ROSbot pages after F27**: the F26 templates were moved onto F27's shared
classes during the merge. The overview has been checked in a browser. The
session and resource pages have not.

Known, deliberately-deferred items (not urgent, no ticket filed):

* Ruff `DTZ` (naive-datetime) findings, left unfixed: `datetime.now()`
  and `datetime.min` in `build/content_manager.py`. The site only ever needs one local timezone
  (the group's own meetup "today"), so naive local dates are correct as
  written — forcing tz-awareness would be a real behavior-risk change with
  no matching `.claude/style_guide.md` rule, not a mechanical lint fix.
* `build/build.py` (~405 lines) is over the style guide's ~300-line guideline.
  Its literate doc's closing observations suggest where to split.

See `process/02-doc/history.md` for the completed-work log.
