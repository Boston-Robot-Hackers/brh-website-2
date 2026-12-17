# Project Spec

## App Name
Boston Robot Hackers Website (brh-website-2)

## Description
* Static marketing/community website for **Boston Robot Hackers**, a
  Boston-area robotics club that meets monthly at Artisans Asylum in
  Allston, MA.
* Built with Python + Jinja2 + Markdown content; `build/build.py` renders
  everything in `content/` and `templates/` to static HTML in `output/`.
* GitHub Actions builds and deploys `output/` to GitHub Pages on every
  push to `main` — no server-side runtime, database, or accounts.
* Areas reachable from the top nav: **Home** (mission text + highlighted
  news + upcoming meetings), **Meetings** (upcoming and past meetings,
  iCal/TXT feeds), **Learn** (curated external robotics resources),
  **Members** (member directory/profiles), **Projects** (community project
  listings), and **About** (mission, meeting info, contact).
* **What's New** (news/announcements archive) is linked from Home rather
  than the top nav.
* *Featured-program links*: special badge-styled top-nav links to
  standalone program sections. Currently **Pupper** (a project page) and
  **Build-A-ROSBot** (a program section with an overview, one page per
  session and one page per resource, each a Markdown file).

## Goals
* Give Boston Robot Hackers a public front door: explain who the club is,
  where and when it meets, and how to join.
* Showcase the community's activity — news, meetings, member profiles,
  and projects — kept current via Markdown content edits, not code
  changes.
* Convert visitors into members: a Join card on Home takes an email and opens
  an external Google Form with it filled in (`config/site.json`'s
  `signup_form_url` and `signup_email_field`).
* Point newcomers and existing members at curated learning resources for
  robotics (ROS, CV, ML, SLAM, motion planning, etc.).
* Stay simple to maintain: plain Markdown + frontmatter content, no CMS,
  no backend, cheap/free static hosting on GitHub Pages.

## Non-Goals
* No user accounts, login, or authentication — content editing is
  file-based (Markdown + git), not through the live site.
* No dynamic/server-side behavior — everything is pre-rendered at build
  time to static HTML.
* No in-site data collection (signup, RSVPs, forms) — those are delegated
  to external tools (Google Forms, Eventbrite links in news posts). The Join
  card's email goes straight to Google Forms; the site never stores it.
* No e-commerce, payments, or member-only/gated content.
* No mobile app — responsive static web only.

## Key Users
* **Prospective members** — browse Home/About/Learn, decide whether to
  join, and use the Join card or the About page's link to request an invite.
* **Current club members** — check upcoming meetings, read news/updates,
  browse projects and the member directory, use Learn's curated links.
* **Club organizer(s)** (currently Pito Salas, per `content/about.md`) —
  the site's content maintainer: adds news/meeting/project/member entries
  as Markdown files and edits `config/site.json` for site-wide text.
