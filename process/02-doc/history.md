# History

Completed-work log. `process/02-doc/current.md`'s `## Open` section is the only
part that matters for new work; entries move here once done, per
`.claude/process.md`'s checkpoint step.

## 2026-12-17 (old branches deleted)

* Only `main` is left on GitHub. Two deleted branches held unmerged work:
  `factory/bootstrap` (18b4c07, an unattended "software factory") and
  `copilot/code-review-rules-correction` (71ec53d, a February refactor, pull
  request 8).

## 2026-12-17 (F28 link previews)

* Every page has a description and a preview title and image, so shared links
  show a summary and photo. The user checked one in Messages.
* The meeting address is one setting, `meeting_place` in `config/site.json`, and
  template comments no longer ship in pages.
* F28 was cut down from "tidy templates". The feature file lists what was dropped.

## 2026-12-17 (F32 sitemap and event data)

* The build writes `sitemap.xml` and `robots.txt`, and puts schema.org event data
  on the announcement page of each main meeting with a confirmed speaker and
  topic. Hands-on meetings are left out, since they aren't publicized.
* Google's Rich Results Test accepts the event. Upcoming talks also say they're
  free and link to Eventbrite (chore 55), which clears its one warning.

## 2026-12-17 (F31 Join card on Home)

* A Join card beside the intro replaces the home page QR code and the join link
  in the mission text. It opens the Google signup form with the visitor's email
  filled in.
* `config/site.json` has `signup_form_url` and `signup_email_field` in place of
  `signup_url`.
* Removed the QR generator, and the `segno`, `zxing-cpp` and `pillow` packages.
* Removed the "Home | Community" line and the red "Community" label above the
  home page title (chore 52).
* Moved the home page photo directly under the menu bar, with the Join card
  across its bottom edge, and removed the photo's caption (chore 53).
* Tests no longer write to the real `output/` (chore 54), so there's no need to
  rebuild after running them.
* Deleted the local branch `saved/airmail-strip` (was `8fc8ce8`), F30's unused
  earlier design.
* Fixed the ROSbot parts list's Build Pack link, and typos there and on the
  speaker FAQ (chore 51).

## 2026-12-17 (F30 closed, safer deploys)

* Closed F30. The first scheduled deploy succeeded, about six hours after its
  05:20 UTC slot, and the user checked the airmail row in Safari.
* `make deploy` lists the changes and asks before it commits and pushes
  (chore 50).

## 2026-12-16 (Airmail row polish, images restored)

* The airmail row lines up with the line under "What's New", its stripes are
  thinner, and the date matches the title's size and color.
* Restored `apr4.png`, `hand1.png`, `hand2.png` and `skyler2.jpeg` in
  `images/meetings/`. They were deleted by accident and published by
  `make deploy`, which broke images on three posts.
* The user reworded the join link in `content/home.md` to "→→JOIN BOSTON ROBOT
  HACKERS".

## 2026-12-16 (F30 next talk in What's New)

* The next talk now leads What's New on Home, as a crinkled airmail row with the
  speaker's photo as a stamp. It replaces the line of meeting dates above the
  photo.
* `speaker_bio` is a new optional field in `content/calendar.yaml`.
* The Upcoming Meetings rail lists the four soonest other meetings, in place of
  a 60-day window.
* News lists show "Posted" dates, matching the order they're sorted in.
* `deploy.yml` also builds daily, on Boston time, so a past talk drops out
  without a push.
* Meeting selection moved to the new `build/next_meetings.py`, which brought
  `content_manager.py` and `page_builder.py` under 300 lines.
* A postcard and a strip below the photo were tried first. F30 stays open until
  the first scheduled deploy is confirmed.

## 2026-12-16 (February and April speakers)

* Feb 11: Nikhil Rai, "When and why does a robot require a real-time operating
  system?". Apr 8: Bruce Blumberg, "Topics in Robotics".
* Each has a calendar entry and an announcement page with the full bio.
* Nikhil's announcement uses `images/news/qnx-dashboard.jpeg`, a screenshot
  the user supplied.
* Added the April main meeting and the April 7 hands-on meeting to
  `content/calendar.yaml`.
* Dropped the Nov 11 and Dec 10 reminders from `current.md`, since both
  meetings have passed.

## 2026-11-21 (ROSbot list summaries inline)

* Chore 49: on the Build-A-ROSBot overview, each session's and resource's
  `summary` now follows its link on the same line, after an em dash.
* Removed the `display: block` rule on `.rosbot-list__summary`. Checked in
  headless Chrome.
* The user's content edits went in with it: longer session 1 and 2 summaries,
  and the parts list rewritten as "What you will need".

## 2026-11-17 (F29 ROSbot session details)

* **F29 closed**: session pages now show `medium` ("Format:"), `schedule` and
  `summary` from the front matter in the header, each only when set.
* Template-only change in `templates/details/rosbot-session-detail.html`,
  reusing existing header classes; no new CSS.
* Two tests in `tests/test_rosbot_section.py` cover set and unset fields.

## 2026-11-17 (Build-A-ROSBot content)

* The overview now describes the program and who can take part.
* Sessions are now 1 Kick-off Meeting, 2 Troubleshooting ROS 2 and 3
  Assembling Maker's Pet. The old "First Motion" placeholder was removed.
* The session template now matches them: `medium` and `schedule` fields, and
  "Objectives for today", "By the next meeting" and "Notes" sections.
* Typos fixed across the ROSbot pages.

## 2026-11-17 (Dec 10 speaker change)

* Addisu Taddese cancelled. Joe Jones replaces him with "The Unlikely Story of
  Roomba: Birthing the World's Favorite Robot".
* The announcement was renamed from `30-` to `33-december-talk-announcement.md`
  and given `published_date` 2026-11-17, so it lists first in the news.
* `images/news/roomba.jpeg` is a Roomba product photo, padded to a square with a
  blurred background so the 160px square thumbnail doesn't crop the robot.
* Addisu's headshot is still in `images/news/`, unused.

## 2026-11-05 (F27 CSS shared styles, scales and file split)

* **F27 closed**: CSS declarations went from 831 to 713 (14% fewer), and lines
  from 1,588 to 1,523.
* `main.css` and `shared.css` became `base.css`, `layout.css`, `components.css`
  and `pages.css`. The build copies every file in `css/`.
* Seven `--fs-*` sizes replace 28 font sizes, and 620, 760 and 980px replace ten
  breakpoints.
* Near-identical styles were made identical, at the user's request: `.panel`,
  `.label`, `.section-heading`, `.note`, `.meta`, `.placeholder`,
  `.detail-title`, shared button sizing, the `--rule` and `--rule-strong`
  dividers, one muted grey and two corner radii.
* Fixed F24's phone nav rules, which never applied because they came before the
  rules they meant to override.
* `tests/test_css_structure.py` locks in the scales and shared styles.

## 2026-11-05 (F26 Build-A-ROSBot section)

* **F26 closed**: a new Build-A-ROSBot section with an overview at
  `rosbot.html`, a page per session, and a page per resource. Each page is a
  Markdown file under `content/rosbot/`, and the overview lists new files
  automatically.
* Sessions are ordered by a required `session` number and link to their
  previous and next session. Resources are ordered by an optional `order`,
  then by title.
* The top nav has a Build-A-ROSBot link after Pupper. Both now share the
  `site-nav__featured-link` class.
* The spec's area list now includes Meetings and featured-program links
  (chore 47).
* The content is placeholders: two sessions and one resource, plus a
  `_template.md` in each folder.

## 2026-11-05 (F25 delete dead code)

* **F25 closed**: removes 12 unused CSS classes and 7 unused variables, about 144
  lines of CSS.
* `data-bs-theme` is now `data-theme`, and the leftover Bootstrap `!important`
  rules, class names and comments are gone.
* Also removed: the nav's smooth-scroll code, `image_classes` and the empty
  `extra_head` block.
* `tests/test_no_dead_css.py` now fails on any unused CSS class or variable.

## 2026-11-05 (F24 layout and accessibility bugs)

* **F24 closed**: fixes the bugs from the HTML and CSS audit. No page scrolls
  sideways at 375px wide, down from 10 of 61.
* The nav stops being sticky at 980px and below. One `--nav-offset` variable keeps
  linked headings and the sticky sidebar clear of it.
* Headings are responsive again, since fixed sizes no longer override `clamp()`.
* Light mode `--primary` is now `#d00029`, and feed buttons are solid amber with
  dark text.
* Home's meeting rows are real links, and their JavaScript handler is gone.

## 2026-11-05 (F23 remove the hero concept)

* **F23 closed**: `content/heroes/`, `components/hero.html` and
  `build_hero_content` are gone. Home's mission text is in `content/home.md`, and
  `home-lead.html` renders it with the "Next…" line.
* The Projects intro is in its page template, through a new `intro` block in
  `layouts/page.html`. The About, Learn and Members intros are cut.
* Main pages use the default banner, reversing that part of F09. Detail page
  overrides stay.
* F14 is rescoped, since little of its repeated envelope remains.
* **Meetings header (chore 46)**: the intro, the hands-on schedule line and the
  standalone title are gone. The location note and feed buttons now sit on the
  "Upcoming Meetings" line, which reverses F22's schedule line.

## 2026-11-05 (F22 meetings card grid)

* **F22 closed**: `meetings.html` is now a responsive grid of main meeting cards,
  with an optional `blurb` field in `content/calendar.yaml`.
* Hands-on meetings are replaced there by one schedule line, and meetings with no
  topic by a line of dates. Their anchors still resolve.
* The banner and intro text stay. The user signed off on the browser check.
* Tests: 239 passed. Ruff clean. Literate docs refreshed for `page_builder` and
  `news_links`.

## 2026-11-05 (Jan 14 announcement)

* Tully Foote on Intrinsic Core is the Jan 14 talk. The calendar entry is
  filled in, and `31-january-talk-announcement.md` is published with the
  user's headshot of Tully. Open items for it are in `current.md`.
* Tests: 225 passed. Ruff clean. No build module changed, so no literate docs
  to refresh.

## 2026-11-04 (Dec 10 announcement; test no longer wipes output; chores 42-43)

* **Chore 42**: Addisu Taddese is the Dec 10 speaker. The calendar entry is
  filled in, and `30-december-talk-announcement.md` is published with the
  user's photo. Open items for it are in `current.md`.
* **Chore 43**: `tests/test_meetings_content_preserved.py` deleted the real
  `output/` on every test run, so the local site lost images until the next
  build. Its fixture now builds into a temp directory. Deploys were not
  affected, because `make deploy` builds after testing and CI only builds.
* Tests: 225 passed. Ruff clean. No build module changed, so no literate docs
  to refresh.

## 2026-11-04 (F21 hands-on meetings in the iCal feed; chore 41)

* **F21**: `meetings.ics` now includes hands-on meetings, reversing F17's
  main-only decision. The feed has 35 events: 18 main and 17 hands-on.
  * Hands-on events are titled `Boston Robot Hackers hands-on meeting` and run
    6:00–8:00pm, using the existing `meeting_duration_minutes`.
  * Event IDs did not change, so existing subscribers' events update in place.
  * The user confirmed a calendar-app import.
* **Chore 41**: past main meetings now have real feed titles.
  * Added `speaker` and `topic` to 12 past meetings, from their announcements.
  * Linked the Jul 9 and Aug 6 entries to their announcements.
  * Fixed "Dorff", "Biometric" and "Ryder" in two news titles.
* Tests: 224 passed. Ruff clean. Literate docs refreshed for `content_manager`
  and `build`. Site build clean.

## 2026-11-04 (Calendar newest first; hands-on dates moved; chores 39-40)

* **Chore 39**: `content/calendar.yaml` is now kept newest first. The build
  sorts by date, so the loaded data did not change.
* **Chore 40**: four hands-on meetings moved to the second Wednesday: Nov 11,
  Dec 9, Feb 10 and Mar 10. Each keeps its `id`, so calendar subscribers see
  the event move.
* Tests: 221 passed. Ruff clean. No Python changed, so no literate docs to
  refresh. Full site build not run.

## 2026-11-02 (Speaker page becomes an FAQ; chore 38)

* The user rewrote `content/pages/speaker-tips.md` as "FAQ For Speakers".
* **Chore 38**: the test looked for exact phrases, so the rewrite failed the
  suite. `test_speaker_tips_has_content` now only checks that the file has a
  non-empty body.
* A rename to `speaker_faq.md` was tried and reverted, to keep the existing
  `speaker-tips.html` link.
* Tests: 221 passed. Ruff clean.

## 2026-10-28 (Nov 12 double bill; chore 37)

* **Chore 37**: Husan Mavlonov (Defex Robotics) gives a short talk,
  "Robots for Connector Assembly", before Yun Chang's featured talk on
  Nov 12.
  * The announcement has a new agenda, title, excerpt, Short Talk section,
    and a robot-arm image with its background removed.
  * `calendar.yaml` mentions Husan in `text`. `speaker`/`topic` stay Yun's,
    since a meeting holds one talk.
  * `published_date` bumped to 2026-10-28 so the post tops What's New.
* Tests: 221 passed. Ruff clean.

## 2026-10-28 (F20 closed: text list shows every upcoming meeting; chores 34-36)

* **F20**: `upcoming-talks.txt` lists every future meeting, both kinds, not
  just confirmed talks. `get_upcoming_talks` became `get_upcoming_meetings`.
  * The user rewrote the template: "Main Club Meeting" blocks with
    Speaker/Topic (or "TBD"), and short hands-on blocks. The register and
    schedule lines are gone, so `registration_url` is no longer required.
  * The filename and URL are unchanged. A new test guards against trailing
    whitespace.
* **Chore 34**: removed the dead `compact-meeting-card` branch.
* **Chore 35**: a missing `content/calendar.yaml` now fails the build.
* **Chore 36**: removed `classify_meeting`; callers read `metadata["kind"]`.
* Tests: 221 passed. Ruff clean.

## 2026-10-28 (F19 closed: single calendar file, full calendar page)

* **F19**: `content/calendar.yaml` replaces the 35 `content/meetings/*.md`
  files as the one meeting schedule, loaded by the new
  `build/calendar_source.py`.
  * A `defaults` block plus per-entry overrides; an entry needs only `date`
    and `kind`. Unknown keys, bad kinds, bad dates and duplicate ids fail
    the build.
  * Migrated meetings keep their old ids via `id:`, so `meetings.ics` UIDs
    are unchanged. The Jan 2027 main meeting moved to **2027-01-14**.
* `meetings.html` is now a full calendar (upcoming, then past, details
  inline, iCal/TXT links), split at build time. The month cards, their
  sort/filter JavaScript, and per-meeting detail pages are gone; links
  without an announcement go to `meetings.html#<id>`.
* **Chore 32**: dev dependencies moved to `[dependency-groups] dev`.
* **Chore 33**: F10/TF10 restored from git history into the `deferred/`
  folders; the abandoning commit had deleted them.
* Literate docs: new `03-calendar_source.md`; the later chapters shifted to
  `04-content_manager`, `05-page_builder`, `06-build`.
* Tests: `uv run pytest`: 220 passed. `ruff check` / `ruff format --check`
  clean.

## 2026-10-26 (F18 closed: standalone content pages, Tips for Speakers)

* **F18**: each `content/pages/<slug>.md` builds to a top-level
  `<slug>.html` in the site layout, with About highlighted in the nav. A
  missing `title` fails the build. About links each page by hand.
* First page: **Tips for Speakers** (`speaker-tips.html`), drafted by
  Claude and rewritten by the user. Linked from About's new "Speaking at
  BRH" section.
* **Chore 30**: italics on About-style pages use a new `--emphasis` color
  token (violet, light and dark values).
* **Chore 31**: ruff `task-tags` now also covers `Created`/`Updated`, so
  October header dates no longer trip ERA001.

## 2026-10-26 (content: October 15 meeting report)

* New `content/news/29-october-meeting-report.md`, the summary of Arjun
  Viswanathan's talk on RL for multimodal locomotion (Husky-Beta).
* Linked from `content/meetings/25-meeting.md` via `report:`.
* **Chore 29**: `ruff check` was failing on 26 ERA001 hits from the
  hook-stamped `# Version: N` header line; fixed by adding `Version` to
  ruff's `task-tags` in `pyproject.toml`.

## 2026-09-21 (process: synced to the canonical j3 kit)

* Moved `02-doc`, `03-features`, `04-tasks`, `05-issues` under `process/`
  and added `process/01-literate/`; updated every path reference.
* Synced `.claude/` from `~/mydev/j3`: commands, session-start hook,
  `literate.md`, `bootstrap.md`, templates (new `pre-commit.template`,
  `Makefile.template`).
  * Kept this repo's `settings.json` (project-specific) and
    `ruff.toml.template` (re-added its step to `bootstrap.md`).
  * Resolved a leftover git merge conflict in `bootstrap.md` locally; **j3's
    own copy still contains the conflict markers**.
* Style guide is now j3's v4.1 with the local `[ruff: …]` markers re-added.
* **Header convention**: all 26 `.py` files converted to comment-style
  headers. `.githooks/pre-commit` (installed, `core.hooksPath` set) stamps
  `Version`/`Created`/`Updated` on commit.
* Added `Date Created:` to the 9 older task files (dates from git history),
  and `template.md` to `process/03-features/`, `04-tasks/`, `05-issues/`.
* `ruff` is now a dev dependency; `ruff check` and `ruff format --check`
  are clean.
* **Literate docs baselined** for all 6 `build/` modules in
  `process/01-literate/`.
* Upstreamed to j3: `bootstrap.md` conflict fix and the Python 3.9 hook
  fix (a151c9a); `ruff.toml.template`, its bootstrap step, and the ruff
  markers as style guide v4.2. The two `.claude/` trees now match except
  `settings.json`.

## 2026-09-21 (F11 + F17 closed: upcoming-talks.txt and meetings.ics)

* **F11**: `output/upcoming-talks.txt`, a plain-text list of future main
  meetings with a `speaker` and `topic`, for pasting into emails. Written
  with a UTF-8 BOM (fixes `â€”` when served as `text/plain` without a
  charset). The user hand-edited the template wording; the empty-list
  line was dropped at their request.
* **F17**: `output/meetings.ics`, an RFC 5545 feed of all main meetings,
  past and future, 7:00–9:00pm America/New_York. Validated in tests with
  the `icalendar` library. Past talks are titled "monthly meeting"
  (accepted).
* Home page: orange `TXT` / `iCal` pills beside "Upcoming Meetings".
* New config keys `site_url`, `registration_url`, `meeting_duration_minutes`.
* The duplicate F11 (root-dir detection) was renumbered to F16.

## 2026-09-21 (F10 dropped: pupper subdomain over HTTPS)

* Abandoned by the user; removed `ops/pupper-redirect/`, its test, and the
  F10/TF10 files. External cleanup is tracked in `current.md`.

## 2026-09-05 (ruff rules made portable via `.claude/` bootstrap)

* The calibrated ruff `select` list was captured as
  `.claude/templates/ruff.toml.template` for `/bootstrap`; style guide
  (then v3.3) gained `[ruff: …]` markers. Fixed a stale
  `.claude/codereview.md` reference.

## 2026-09-04 (fix: meeting-report PDFs 404)

* `build/asset_manager.py` now copies `content/meeting-reports/` to
  `output/meeting-reports/`. Deployed and link-verified.

## 2026-08-27 (content: schedule through March 2027)
* Added 10 new `content/meetings/*.md` entries (26–35) for the full
  Oct 2026–Mar 2027 schedule the user provided: 6 hands-on meetings
  (Oct 21, Nov 25, Dec 16 2026; Jan 13, Feb 17, Mar 17 2027 — all
  Wednesdays, 6–9pm, reusing the generic `6-hands-on-meeting.md`
  announcement) and 4 monthly meetings with speaker not yet set
  (Dec 10 2026; Jan 7, Feb 11, Mar 11 2027 — all Thursdays, 7–9pm,
  `text: "Speaker and topic to be announced."`, no `announcement` field).
* Oct 15 and Nov 12 2026 monthly meetings already existed
  (`25-meeting.md`, `24-meeting.md`) and matched the given schedule — no
  changes needed there.
* Verified: full build succeeds (35/35 meetings, up from 25), TBD
  meetings render "Speaker and topic to be announced." with no broken
  announcement/report links on `meetings.html`; `uv run pytest` 131/131,
  no regressions.

## 2026-08-27 (content: October 15 meeting + Arjun Viswanathan talk)
* Added `content/meetings/25-meeting.md` (October 15, 2026, kind: main)
  and `content/news/26-arjun-viswanathan-talk-announcement.md` (full
  announcement: agenda, featured-talk description, speaker bio), matching
  the existing talk-announcement content pattern.
* Topic: "Reinforcement Learning for Multimodal Locomotion" — Arjun's MS
  thesis at Northeastern's Silicon Synapse Lab, teaching the Husky-Beta
  legged-aerial robot which locomotion mode to use via hierarchical RL.
* No speaker photo supplied; left `image` unset by user's choice — the
  home-page card falls back to its existing text-placeholder styling
  rather than breaking. Can be added later
  (`images/news/arjun-viswanathan.png` + `image` field) if a photo shows
  up.
* Verified: full build succeeds (25 news / 25 meetings, up from 24/24),
  new entry renders on the home page, `meetings.html`, `whatsnew.html`,
  and its own detail page; `uv run pytest` 131/131, no regressions.

## 2026-08-26 (F09 closed: per-page customizable banner)
* F09 (per-page banner image + overlay text) done, all 7 `TF09` steps.
  Optional `banner_image`/`banner_title`/`banner_subtitle` frontmatter on
  any main page's `content/heroes/<page>.md`, or any
  project/member/meeting/news item's own `.md` file, overrides that
  page's banner; unset falls back to `config/site.json`'s new
  `default_banner_image` + `site.title`/`site.subtitle` (identical to
  pre-F09 behavior).
* New `PageBuilder.resolve_banner()` resolves override-or-default and
  applies the correct relative path prefix for the page's own depth
  (`"../"` for one-level-deep detail pages, `""` for top-level pages) —
  needed because the banner image moved from a CSS-relative `url()` to
  an HTML-relative inline `style`, so path resolution now depends on
  where each page itself lives.
* `content/projects/pupper.md` carries the first real override
  (`pupper_resting.jpg` — distinct from the `pupper_standing.jpg` already
  used as the page's own thumbnail).
* Verified with a real Playwright browser check (light + dark) against
  the built `output/`: Pupper shows its own banner, an unmodified main
  page and an unmodified detail page render pixel-identical to before,
  0 console/network errors.
* Tests: `uv run pytest` — 129 passed (was 120; +9 new: 2
  `content_manager` hero-field cases, 5 `resolve_banner` cases, 2
  `banner.html` render cases). `ruff check .` / `ruff format --check .`
  clean except the pre-existing, still-deferred `DTZ` findings.

## 2026-08-20 (F04 + F05 closed: full Option D site redesign)
* F04 (site redesign concept exploration) done: 4 mockup directions —
  A blueprint, B terminal/circuit, C industrial minimal, D a Futurism.com
  editorial homage (the one later implemented) — in
  `design-mockups/f04-site-redesign/`, published as a comparison gallery
  artifact. Discovered `content/projects/pupper.md` is a real, current
  project (Stanford Pupper v3), not hypothetical, so all mockups used its
  real photos/copy. Moved to `done/`.
* F05 (implement Option D in the real site) done, all 18 `TF05` steps
  across 3 phases:
  - **Phase 1**: sitewide CSS variable/typography re-theme (cream/ink/red
    palette, Archivo Narrow), nav + footer redesign (Pupper added as a
    6th nav entry, linking to its existing project page), full home page
    rebuild (lead block, story rivers, rail).
  - **Phase 2**: Learn/What's New/Meetings/Projects/Members/About all
    re-skinned from Bootstrap to the site's own CSS, each with its own
    content-preservation regression test.
  - **Phase 3**: Bootstrap CSS/JS/Icons removed entirely — 11
    hand-authored inline SVG icons replace Bootstrap Icons, a new
    `.page-content`/`.hero` absorbed the layout utility classes Bootstrap
    was providing, added the `box-sizing: border-box` reset Bootstrap's
    reboot.css was quietly supplying.
* Real bugs found and fixed along the way (unrelated to the redesign
  itself): a stray literal "+" rendering as visible text on every page
  (all 3 layout templates); every meeting-detail page overflowing a
  fixed-size thumbnail box with a full paragraph of text; the
  long-dangling `images/robot-logo.png` reference (flagged since F01)
  finally resolved with a user-supplied hand-drawn logo, circle-cropped
  and made theme-aware via `filter: invert()`.
* Content-count parity verified exact across the whole migration: 24
  news / 24 meetings / 9 projects / 14 members — nothing lost.
* Also this session: filled in `process/02-doc/spec.md` (was an unfilled
  template); tightened `.claude/process.md`'s md-brevity rule with a
  concrete bullet-count ceiling after drifting back into pre-rule
  verbosity once.
* `uv run pytest` — 107 passed (up from 78 at session start). Checkpoint:
  `uvx ruff check .`/`ruff format --check .` clean except the 3
  pre-existing, deliberately-deferred `DTZ` findings (unchanged, see
  `current.md`). Committed and pushed on branch `f04-site-redesign` (not
  merged to `main`).

## 2026-08-20 (F03 closed: signup QR code)
* F03 (QR code to signup form on home page header) done: all 5 TF03 steps
  (`TF03.0`-`TF03.4`) done. Moved `process/03-features/notdone/F03-qrcode.md` ->
  `process/03-features/done/` and `process/04-tasks/notdone/TF03-qrcode.md` ->
  `process/04-tasks/done/`.
* Added `signup_url` to `config/site.json` (the group's Google Form,
  confirmed by the user; cross-checked against the hero's existing
  "Request an invite" link — same form via a `forms.gle` short link).
  Build-time QR generation (`qrcode[pil]` dependency,
  `AssetManager.generate_qr_code`) writes `output/images/signup-qr.png`
  from that field — not a checked-in static image, so it stays in sync if
  the URL ever changes.
* Rendered in `templates/layouts/home.html` (index-only), not the shared
  `hero.html` component — that component turned out to also be included
  by `templates/layouts/page.html` (every listing page), which would have
  put the QR on every page instead of just home. Caught by grepping
  template includes before editing, not after.
* Styled with a fixed white "quiet zone" frame independent of the
  light/dark theme variables (`css/main.css`'s `.signup-qr-cta`/
  `.signup-qr-frame`), since QR codes don't recolor safely — verified with
  real Playwright/Chromium rendering (scratch npm install, same approach
  as F01's TF01.7) in both themes, plus confirmed no QR code leaks onto
  `meetings.html`/`whatsnew.html`/`members.html`/a news detail page.
* `uv run pytest` — 78 passed (5 new: `TestGenerateQrCode` in
  `test_asset_manager.py`, `test_signup_qr.py`).
* Also this session: reworked `.claude/process.md`'s "writing .md files"
  rule to default to bullets over prose paragraphs (was producing overly
  narrative feature/task descriptions); fixed a filename mismatch in the
  same file (`task-template.md` -> `task_template.md`, matching the real
  file); updated the conflicting `feedback_md_formatting` memory to match.
* Follow-up styling tweaks per user feedback (chores 17-21 in
  `process/04-tasks/chores.md`): the QR badge went from an 80x80 in-flow block
  top-left of the page to a 100x100 `position: fixed` badge
  (`z-index: 200`) floating over both the sticky nav bar and the hero
  photo; trimmed the white "quiet zone" padding around it (the `qrcode`
  library already bakes its own in); caption text changed to "Join BRH";
  `signup_url` switched from the full Google Forms URL to its
  `forms.gle` short link (confirmed to redirect to the same form),
  cutting the QR from 41x41 to 29x29 modules — less visually busy and
  easier to scan at the small display size.
* Found and removed a second, git-tracked, pre-reorg duplicate
  `build/pyproject.toml` (+ its local `.venv`/`uv.lock`) — chore #18.
  `uv` silently resolved to it instead of root's `pyproject.toml` when a
  command's cwd was inside `build/`, so it was missing the `qrcode`
  dependency just added to root and broke with `ModuleNotFoundError`.
  This is the "three separate pyproject.toml files" issue F02 flagged
  2026-07-30 but never actually removed.
* Checkpoint: ran `uvx ruff check . --fix` (no ruff dependency/config
  existed in this repo before now) — 48 issues auto-fixed (import
  sorting, unused imports, `typing.Dict`/`List` -> builtin generics, an
  unnecessary-key-check simplification), plus 3 more by hand (2 implicit
  `Optional` -> `X | None` per `style_guide.md`, `chmod +x` on 5
  shebang'd files missing the executable bit). Also ran `uvx ruff format .`
  (first-ever formatting pass) — 10 files reformatted, mostly single- to
  double-quote per `style_guide.md`'s own SHOULD rule. Deliberately left 3
  `DTZ` (naive-datetime) findings unfixed — see `current.md`'s `## Open`.
  `uv run pytest` — 78 passed before and after.
* Migrated `process/02-doc/current.md`/`process/02-doc/history.md` to the split CLAUDE.md
  already documented (only `## Open` matters here) but that had never
  actually been done — this file was a flat chronological log with no
  `## Open` section until this checkpoint.
* Committed and pushed as part of this checkpoint.

## 2026-08-19 (F01 closed)
- F01 (dark/light mode correctness) confirmed done: all 8 TF01 steps
  (TF01.0-TF01.7) done, `uv run pytest` — 73 passed. Moved
  `process/03-features/notdone/F01-dark-light-mode.md` -> `process/03-features/done/` and
  `process/04-tasks/notdone/TF01-dark-light-mode.md` -> `process/04-tasks/done/`.
- `process/03-features/notdone/F03-qrcode.md` left alone — it's a one-line idea
  note ("add a qr code on every page to go to the signup form"), not a
  properly formatted feature file, and has no matching task file. Not done,
  nothing to close.
- `process/03-features/notdone/` and `process/04-tasks/notdone/` are now otherwise empty.

## 2026-08-19 (F01 done)
- Executed all 7 TF01 steps for F01 (dark/light mode correctness).
  `css/shared.css`: added a `prefers-color-scheme: dark` block with a
  symmetric slate-scale flip for the 7 neutral variables + 4 shadows;
  brand/accent colors left unchanged (confirmed only used on self-contained
  fills). `templates/layouts/base.html`: inline script syncs
  `data-bs-theme` with system preference before first paint — confirmed
  necessary since 17 templates use Bootstrap's theme-aware `.card`
  component. `css/main.css`: converted the 10 real light-mode-only hex
  colors (meeting-card component) to variables; left 3 bespoke-dark-chrome
  colors hardcoded. Fixed 3 template bugs (`section.html`'s `text-dark`,
  `member-detail.html`'s `bg-light text-dark` badge,
  `news-card.html`'s `border-dark`) using Bootstrap's theme-aware
  equivalents.
- Added `tests/test_css_theme.py` (3 tests). `uv run pytest` — 72 passed.
- Manual visual verification **not done** — no browser tool available in
  this environment. Did a thorough static check instead (confirmed
  `data-bs-theme` + dark CSS block present across all page types in built
  output, no leftover bad classes). Recommend the user spot-check visually
  before considering this fully verified.
- F01 and TF01 marked Done/Tests Written/Test Passing: yes, still sitting
  in `notdone/` (not moved to `done/` — say the word if you want that).

## 2026-08-19 (F01 follow-up: real rendering found a cascade bug, added a toggle)
- User reported dark mode looked "ugly" and asked me to actually look at
  it. Got Playwright working (isolated scratch npm install, no
  `package.json` in this repo) and screenshotted real pages in both modes.
  Found the actual bug: `templates/components/head.html` loaded Bootstrap's
  CSS *after* `shared.css`/`main.css`, so Bootstrap's own `body`/`.card`
  rules won the cascade tie and silently used Bootstrap's default dark gray
  (`#212529`) instead of our palette (`#0f172a`) — in both modes, only
  obviously wrong in dark mode. Fixed by reordering `head.html`. This is
  the kind of bug static analysis/grepping can't catch — needed a rendered
  page.
- User then asked for a manual light/dark toggle (reversing F01's original
  system-preference-only non-goal). Implemented: switched
  `css/shared.css`'s dark block from a `prefers-color-scheme` media query
  to the `:root[data-bs-theme="dark"]` attribute selector; `base.html`'s
  inline script now checks `localStorage` first; added a toggle button to
  the nav bar (`components/navigation.html` + `.theme-toggle-btn` in
  `main.css` + click handling in `script.js`). Verified interactively with
  Playwright (click → attribute flips → survives reload even with OS still
  emulated light).
- Added a regression test locking in the cascade-order fix
  (`test_bootstrap_css_loads_before_custom_css`). `uv run pytest` — 73
  passed. F01/TF01 docs updated with both additions as TF01.2's follow-up
  note and a new TF01.7. Not yet committed.

## 2026-08-19 (removed image-swapping feature)
- Removed the hand-drawn/photo swap mechanism entirely, per user request to
  keep only the photo images: deleted `scripts/set-images.sh` and all of
  `image-sources/` (handdrawn/, photo/, an unused posters/ source, and its
  README). Confirmed `images/news/`'s 10 swap-set files were already the
  photo versions (verified by hash against the old image-sources/photo/
  before deleting it) — no image content changed, just the swap capability
  and its unused source files removed. Updated README.md's Project
  Structure tree to drop the swap-mechanism mentions.
- `uv run pytest` — 69 passed, full rebuild clean.

## 2026-08-19 (F02 closed)
- F02 (codebase structure & consistency review) confirmed done: all 7 TF02
  steps done, `uv run pytest` — 69 passed. Moved
  `process/03-features/notdone/F02-structure-review.md` -> `process/03-features/done/` and
  `process/04-tasks/notdone/TF02-structure-review.md` -> `process/04-tasks/done/`.
- F01 (dark/light mode correctness) remains open in notdone/ — not started.

## 2026-08-19 (images/ cleanup)
- Reorganized images/: deleted 11 orphaned/unreferenced files (Skill.png,
  demo.png, banner-1.png, kalman.png, Robot.png, hardware.png, Network.png,
  projects/midi_blinky.png, projects/pupper_white.jpg, meetings/meeting1.MOV,
  meetings/meeting1-2.jpeg); moved 3 loose-but-real root files (team.png,
  kalman3.png, people.png) into images/news/ to match their content type;
  renamed images/people/ -> images/members/ to match content/members/.
  Updated all cross-references (14 member files' `image:` field, 5 news
  posts).
- Follow-up: also moved the 10-file documented swappable image set (was
  loose at images/ root) into images/news/, since every reference to them
  is from content/news/*.md. Updated scripts/set-images.sh (now writes to
  images/news/) and image-sources/README.md. images/ root now contains only
  the 4 content-type subdirectories, nothing loose.
- Found but did NOT fix (out of scope, flagged to user): images/robot-logo.png
  referenced by templates/components/head.html's preload link doesn't exist
  anywhere in the repo — pre-existing, unrelated to this cleanup.
- Verified: full image-reference resolution scan across all built output
  HTML — zero broken references introduced. `uv run pytest` — 69 passed.
  Not yet committed/pushed.

## 2026-08-19 (chores applied)
- Applied all 16 chores: the 8 pre-existing build/*.py style-guide items plus
  the 8 chores from F02's structure-review findings.
- Content renames: content/members/member_template.md -> pito-salas.md,
  content/projects/project_template.md -> dome-robot.md (both held real live
  content, not templates); 9 other content/members/ files standardized to
  lowercase-hyphens; 3 content/news/ underscore files renamed to hyphens.
  Fixed cross-refs in adam-ring.md, pito-salas.md, and the Dec meeting
  summary news post. Added content/{members,projects}/_template.md as real
  blank scaffolds, excluded from the build via a leading-underscore
  convention in content_manager.py's get_all_content.
- Removed legacy/ (incl. a git-tracked node_modules/), archive/build.py, and
  the dangling rules.md symlink. Created process/05-issues/{open,closed,deferred}/.
  Updated README.md's Project Structure tree (image-sources/, scripts/).
- build/*.py: moved hero HTML generation into a new Jinja template
  (templates/components/upcoming-meetings-hero.html), extracted a shared
  resolve_announcement_report() helper (was duplicated 3x in page_builder.py),
  deleted dead code, fixed import placement/shadowing, added file
  headers/shebangs, fixed a type hint and an indentation bug, wrapped all
  lines over 88 chars.
- Tests: `uv run pytest` — 69 passed (added tests for the leading-underscore
  exclusion and the new resolve_announcement_report helper). Full site
  rebuild verified: same page counts as before, all renamed URLs resolve,
  cross-links updated correctly.
- Not yet committed or pushed.

## 2026-08-19
- Completed F02 (codebase structure & consistency review): all 7 TF02 steps
  done. Findings written up in `process/02-doc/structure-review.md` — 8 numbered
  issues, ordered by priority, each with proposed change and disposition
  (all chore-sized). Headline finding: `content/members/member_template.md`
  and `content/projects/project_template.md` aren't templates — they hold
  Pito Salas's real live profile/project and are published under
  template-looking URLs.
- Added a regression guardrail test (`tests/test_docs_integrity.py`):
  asserts every `.claude/`-relative file referenced from `CLAUDE.md`
  actually exists. `uv run pytest` — 66 passed.
- None of the review's proposed changes have been applied yet — they're
  queued for the user to pick up (as chores, most bundled with finding 1's
  content renames).

## 2026-07-30
- Reviewed build/*.py (build.py, content_manager.py, page_builder.py, asset_manager.py, news_links.py) against .claude/style_guide.md.
- Findings recorded as 8 numbered chores in process/04-tasks/chores.md, not yet applied.
- No code changes made yet — chores are pending pickup.
- Tests: `uv run pytest` — 65 passed.
- Working tree still has pre-existing uncommitted .claude/ restructuring (codereview.md/how_to_be.md/CLAUDE.md/method.md deleted, replaced by process.md/style_guide.md; several other .claude files modified) predating this session — deliberately left uncommitted per user choice, not part of this checkpoint's commit.
