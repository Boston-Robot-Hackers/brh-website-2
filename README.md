# Boston Robot Hackers Website

Static website generator for the Boston Robot Hackers community built with Python, Jinja2 templates, and UV package management.

## Prerequisites

- Python 3.12 or higher
- UV package manager

**Install UV:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Installation

```bash
git clone https://github.com/Boston-Robot-Hackers/brh-website-2.git
cd brh-website-2
uv sync
```

## Usage

### Build the Website

```bash
uv run python build/build.py
```

Output is written to `output/`.

### Run Tests

```bash
uv run pytest
uv run pytest --cov=build
```

## Project Structure

```
├── build/                  # Build system (flat modules, no __init__.py -
│   │                       # importable via pytest's pythonpath, see below)
│   ├── build.py            # Main build script (WebsiteBuilder)
│   ├── content_manager.py  # Loads/processes Markdown content
│   ├── page_builder.py     # Renders Jinja2 templates to HTML
│   ├── asset_manager.py    # Copies static assets, generates CSS
│   ├── next_meetings.py    # Picks which upcoming meetings Home shows, and where
│   ├── news_links.py       # Shared announcement/report link resolution
│   ├── calendar_source.py  # Loads the meeting schedule from calendar.yaml
│   └── ical_format.py      # RFC 5545 escaping/folding for meetings.ics
├── content/                # Markdown source content
│   ├── calendar.yaml       # The meeting schedule (every meeting, one file)
│   ├── home.md             # Home page mission text
│   ├── news/               # News/announcements
│   ├── projects/           # Project descriptions
│   ├── members/            # Member profiles
│   ├── pages/              # Standalone pages linked from About (<slug>.md → <slug>.html)
│   ├── about.md            # About page content
│   └── learn.md            # Learn page content
├── templates/              # Jinja2 templates
│   ├── layouts/            # Base layouts (base, home, page, detail)
│   ├── pages/              # Per-page templates
│   ├── components/         # Reusable partials
│   ├── cards/              # Card components for listings
│   └── details/            # Detail page templates
├── css/                    # Stylesheets, loaded in order: base, layout, components, pages
├── images/                 # Static images, one subdirectory per content type
│   ├── news/               # News images
│   ├── meetings/           # Meeting images
│   ├── members/            # Member photos
│   └── projects/           # Project images
├── scripts/                # JavaScript
├── config/
│   └── site.json           # Site-wide text strings and configuration
├── tests/                  # Pytest test suite
├── pyproject.toml          # Root dependencies (Python 3.12+)
└── output/                 # Generated website (not committed)
```

## Architecture

The build system lives in `build/` and is composed of these modules, orchestrated by `WebsiteBuilder` in `build/build.py`:

- **`content_manager.py`** — Loads and processes Markdown files using `python-frontmatter` and the `markdown` library (with codehilite, fenced_code, tables, toc extensions). Handles date parsing from frontmatter.
- **`page_builder.py`** — Renders Jinja2 templates and writes HTML files to `output/`. Handles both listing pages and per-item detail pages (news, projects, members), plus the meetings calendar page.
- **`asset_manager.py`** — Copies static assets (CSS, images, scripts) to `output/` and generates Pygments syntax highlighting CSS.
- **`next_meetings.py`** — Picks the next main meeting, which leads What's New on the home page, and the four soonest others for the Upcoming Meetings rail.
- **`news_links.py`** — Resolves a meeting's `announcement`/`report` references (or a news item's own `slug`) to the news item's actual output filename, shared by both `content_manager.py` and `page_builder.py` via the `NewsResolver` class.
- **`ical_format.py`** — Meeting-time parsing plus iCalendar text escaping, CRLF line endings, and 75-octet line folding for `output/meetings.ics`.

There's a single `pyproject.toml` at the repo root (Python 3.12+, one `.venv`). `build/` has no `pyproject.toml` of its own and its modules aren't a real Python package (no `__init__.py`) — they're imported as flat top-level modules. This works via two mechanisms: running `build/build.py` directly puts its own directory on `sys.path`, and `pytest.ini_options.pythonpath = ["build"]` in the root `pyproject.toml` does the same for tests.

## Content Files

All content is Markdown with YAML frontmatter. Dated files use the `YYYY-MM-DD-slug.md` naming convention (the date is extracted from the filename if not given in frontmatter).

All `date:` frontmatter fields use ISO `YYYY-MM-DD` — the single canonical format. `parse_date` accepts nothing else and the build fails loudly (naming the file) on any other value.

| Directory | Key frontmatter fields |
|---|---|
| `content/news/` | `title`, `date`, `image`, `excerpt`, `highlight` (bool — only highlighted posts appear on homepage), `published_date` (when the post was actually written; used to sort What's New and the homepage — see note below), `slides_pdf` (path under `content/meeting-reports/`, shown as a download button), `type` (always `news`) |
| `content/members/` | `name`, `image`, `hashtags` (validated against `config/site.json`'s `valid_hashtags`), `featured`, `github`, `linkedin`, `website`, `projects` (slugs linking to `content/projects/`), `opentowork` |
| `content/projects/` | `title`, `image`, `excerpt`, `text`, `status`, `date`, `lead`, `members`, `github` |
| `content/pages/` | `title` (required), optional `banner_image`/`banner_title`/`banner_subtitle`. Each file builds to a top-level `<slug>.html`; link it by hand from `about.md` |
| `content/home.md` | Home page mission text. The upcoming meetings line below it comes from `content/calendar.yaml`. Other page intros live in their page templates' `intro` block |

Any content item (news, project, or member) can also set `banner_image`, `banner_title`, `banner_subtitle` to override that page's banner; unset fields fall back to `config/site.json`'s `default_banner_image`/`title`/`subtitle`.

### Meetings: `content/calendar.yaml`

Every meeting lives in one file, which feeds the meetings calendar page, the home page's upcoming meetings, `upcoming-talks.txt`, and `meetings.ics`.

* `defaults` holds `location` plus per-kind (`main`, `handson`) fields such as `time` and `text`; any entry field left out falls back to these.
* Each entry under `meetings` needs only `date` (ISO `YYYY-MM-DD`) and `kind` (`main` or `handson`). Optional fields: `speaker`, `speaker_bio` (one short phrase that follows the name after a comma, shown with the next talk on the home page), `topic`, `text`, `blurb` (about 120 characters, what the talk is about, shown on the meetings page's card instead of `text`), `time`, `location`, `announcement` (filename of the linked news post), `report` (filename of the follow-up news post).
* `upcoming-talks.txt` lists every meeting from the build date on, both kinds. A main meeting shows its speaker and topic once both are set, else "TBD"; both are also needed for a named event in `meetings.ics`.
* `id` is optional for new meetings (derived as `<date>-<kind>`). Existing ids must never change: each is the meeting's `meetings.ics` event UID and its `meetings.html#<id>` anchor.
* An unknown key, bad `kind`, bad date, or duplicate id fails the build, naming the entry.

**Note on dates**: a news item's `date` is its associated *meeting* date (used for detail-page display and for the meeting's own `announcement`/`report` links), while `published_date` is when the post itself was written — that's the field What's New and the homepage sort by, so a meeting report written the day after its meeting sorts by that day, not by the (earlier) meeting date.

## Templates

Jinja2 templates in `templates/`:
- `layouts/` — `base.html`, `home.html`, `page.html`, `detail.html`
- `pages/` — One template per page (`index.html`, `about.html`, `members.html`, `projects.html`, `whatsnew.html`, `meetings.html`, `learn.html`)
- `components/` — Reusable partials (`head.html`, `navigation.html`, `home-lead.html`, `join-card.html`, `footer.html`, `banner.html`, `icons.html`, `upcoming-meetings-calendar.html`, `next-meeting.html`, `calendar-entry.html`)
- `cards/` — Card components for listings
- `details/` — Detail page templates for individual items

## Configuration

`config/site.json` — Site-wide text strings (title, section titles, button labels, footer text), plus `site_url` and `meeting_duration_minutes` (used by `upcoming-talks.txt` and `meetings.ics`). `description` and `default_banner_image` are what link previews show for pages without their own text or image. `meeting_place` is the address shown on Home and Meetings, `registration_url` is the Register button's link, and `signup_form_url` and `signup_email_field` drive the Join card. Available in all templates as the `site` context variable.

The build also writes `sitemap.xml`, `robots.txt`, and schema.org event data on the announcement page of each main meeting with a confirmed speaker and topic. All of it comes from existing content (`build/discovery.py`).

## Deployment

GitHub Actions automatically builds and deploys to GitHub Pages on push to `main`. The `output/` directory is not committed.

## License

MIT — see [LICENSE](LICENSE)
