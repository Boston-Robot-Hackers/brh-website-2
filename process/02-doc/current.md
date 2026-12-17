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

**F30, next talk in What's New**: built and live. It stays in `notdone/` until
TF30.5 is confirmed:

* Check that the first scheduled deploy ran (daily at 05:20 UTC, from
  2026-12-17): `gh run list --event schedule`.
* The airmail row has only been checked in Chrome. Its crinkled edge is an SVG
  filter, so look at it in Safari too.
* An earlier version, a strip below the photo, is on the local branch
  `saved/airmail-strip`. Delete it once it's not wanted.

**Broken images on three posts**: commit `d06516b` (`make deploy`, 2026-12-16)
deleted four images that published posts still use. Restore them with
`git checkout 51d36d5 -- <path>`, or edit the posts:

* `images/meetings/apr4.png` in `content/news/21-april-meeting-summary.md`
* `images/meetings/hand1.png` and `hand2.png` in
  `content/news/10-meeting-announcement.md`
* `images/meetings/skyler2.jpeg` in `content/news/11-fourth-meeting.md`

**New meeting photos not used yet**: the same commit added 9 photos and 3 videos
to `images/meetings/`, probably for a Dec 10 report. No page uses them.

**Home page ideas not decided**: replace the QR code with a Join button, and drop
the "Home | Community" line.

**Speaker page follow-ups**: `content/pages/speaker-tips.md` is now an FAQ,
and these are still open:

* The page title is "FAQ For Speakers", but the link at `content/about.md:33`
  still says "Tips for Speakers". The filename and URL stay `speaker-tips`,
  by the user's decision.
* Typos: "bstract", "When are the meetings ?", a stray colon after "What info
  do you need from the speaker?", and "which I need those in order to".
* The "Title of the talk" list is indented four spaces, so it probably renders
  as a code block. Rendered output not checked.

**Open features (none started)**: F12 (build as a real package), F13 (unify
CI/local build invocation), F14 (reduce page-builder boilerplate), F15
(remove inline styles), F16 (robust root-dir detection). None has a task
file yet.

**HTML and CSS cleanup**: what remains from the 2026-11-05 audit,
in the recommended order:

* Tidy templates: planned as F28, parked and awaiting the user's go. Its feature
  and task files are in `notdone/`.
* Replace inline image styles in content files. F15 is out of date and should be
  rewritten around this. It also removes the `!important` F24 added.

**Tests overwrite local output**: `tests/test_upcoming_talks.py` and
`tests/test_ical_feed.py` build into the real `output/`, so running the tests
leaves test data (dated 2026-09-18) in `output/upcoming-talks.txt` and
`meetings.ics`. Deploys aren't affected, since CI builds without running tests.
Rebuild after testing locally. Same kind of bug as chore 43; not fixed yet.

**ROSbot session content**: session 1 still has an "Install with xxxx"
placeholder. Session 3's "By the next meeting" names no tutorial steps yet,
and sessions 2 and 3 have empty Notes sections.

**ROSbot "What you will need" page** (`content/rosbot/resources/parts-list.md`):

* The Build Pack link's target is its own title, not a URL, so the link is
  broken.
* Typos: "scenaraios", "ROS om WSL", "ypu", "At at least", and a stray "/"
  after the Pixi link.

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
