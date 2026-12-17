---
version: "1.7"
generated: "2026-12-17"
---

# build — orchestrating the whole site

## Theory of operation

`build.py` is the entry point: `uv run python build/build.py` produces the
complete static site in `output/`, which GitHub Pages then serves. It does
little work itself. Its job is **wiring**: construct the collaborators, define
the content types, and call each page builder in order.

```mermaid
flowchart TD
    WB["WebsiteBuilder"] --> CM["ContentManager<br/>(content → dicts)"]
    WB --> PB["PageBuilder<br/>(dicts → HTML)"]
    WB --> AM["AssetManager<br/>(copy CSS, images)"]
    WB --> J["Jinja environment<br/>+ filters"]
    CM --> NL["news_links"]
    WB --> IF["ical_format"]
    WB --> NM["next_meetings"]
```

## Setup: paths, config, and Jinja

The constructor resolves the project root, loads `config/site.json`, and builds
one shared Jinja environment with three custom filters:

- `format_date` → "October 15, 2026" for cards and pages.
- `long_date` → "Thursday, October 15, 2026" for the upcoming-meetings text list.
- `ics_text` → RFC 5545 escaping for the calendar feed.

One environment shared by every collaborator means templates behave identically
wherever they're rendered.

The root is detected from the **current working directory's name** (`build/`
vs. repo root). That works for both documented invocations, but it's inference
from a naming convention; F16 proposes deriving it from `__file__` instead.

## Content types as data

Each content kind is declared once as a `ContentType`: directory, sort order,
detail template, listing template, output filename. For example, news sorts
by `published_date` descending and renders `details/news-detail.html`. The page
builders then look types up by name instead of repeating that configuration.

Meetings are **not** a content type any more. They come from
`content/calendar.yaml` through `ContentManager.load_meetings`, which the home,
What's New, and meetings page builders all call.

## The page builders

Each `build_*_page` method follows the same recipe:

1. Load content through `ContentManager`.
2. Optionally build detail pages (with cross-link maps).
3. Render the listing fragment.
4. Write the page with `PageBuilder.build_page`, using the default banner from
   `resolve_banner({})`.

The interesting variation is in **cross-linking**. `build_projects_page` builds
a map from project slug to the members working on it, by inverting each
member's `projects` list:

```python
for member in members:
    for slug in member["metadata"].get("projects", []):
        members_map.setdefault(slug, []).append({...})
```

That's a classic *inverted index*: members declare projects, and the build
derives the reverse relation so project pages can list members without anyone
maintaining it by hand. `build_members_page` builds the forward map, with
different relative URLs for detail pages (`../projects/...`) and the listing
page (`projects/...`).

`parse_learn_sections` is the odd one out: it parses `learn.md` by splitting on
`---` and matching link lines with regexes, turning a Markdown resource list
into structured cards with icons chosen by keyword.

### Home: deciding, then rendering

`build_index` shows the split of duties in three steps. `ContentManager` loads
the future meetings, `next_meetings` picks which go where, and `PageBuilder`
prepares them for the templates:

```python
next_main, rail_meetings = split_home_meetings(
    self.content_manager.get_future_meetings()
)
```

Before any of that, it checks that `signup_form_url` and `signup_email_field`
are set. The Join card's form is built from both, and Jinja renders a missing
value as an empty string, so **a typo in config would otherwise publish a Join
button that goes nowhere**.

`build()` makes the same check, before anything else, for the settings every page
uses: the site address, description, default photo and meeting place. The first
three feed the **link preview tags** in `layouts/base.html`.

### Standalone pages: a folder instead of a method

`build_content_pages` is the one builder that isn't tied to a single page.
It renders **every** `content/pages/<slug>.md` to a top-level `<slug>.html`,
so adding a page (like Tips for Speakers) is a content change, not a code
change:

```python
for page_file in sorted(pages_dir.glob("*.md")):
    page = self.content_manager.process_markdown_file(page_file)
    if not page["metadata"].get("title"):
        raise ValueError(f"{page_file}: missing required 'title'")
```

- **Why check `metadata`, not `page["title"]`**: `process_markdown_file`
  defaults a missing title to `"Untitled"`, which would publish silently.
  The raw frontmatter is the only place the omission is still visible.
- **Title in the template**: the page template renders the title itself. Banner overrides still work because `resolve_banner` reads the
  page's own frontmatter.
- **Linking is manual**: About links each page by hand. There's no
  generated index, because one or two pages don't need one.

### A whole section, delegated

The Build-A-ROSBot section is bigger than one page: an overview, a page per
session, and a page per resource. Rather than grow `build.py`, which is
already past the file-length guideline, `build()` hands it off in one line:

```python
RosbotSection(self.content_manager, self.page_builder).build()
```

- **Same collaborators**: the section reuses the builder's `ContentManager`
  and `PageBuilder`, so markdown processing, banners, and the Jinja filters
  behave exactly as they do everywhere else.
- See `07-rosbot_builder.md` for how it loads, orders, and renders the pages.

## The two feeds

Two outputs aren't HTML pages. Like `build_index`, both validate their config
first:

```python
def require_config(self, *keys: str):
    for key in keys:
        if not self.site_config.get(key):
            raise ValueError(f"config/site.json is missing {key!r}")
```

- **`build_upcoming_talks(today)`** renders `upcoming-talks.txt`, every
  upcoming meeting as plain text for pasting into emails. It requires only
  `site_url`. It's written with a **UTF-8 BOM** so browsers decode em dashes
  correctly even when a server's `text/plain` header omits the charset.
- **`calendar_events()`** loads the meetings with their configured length. The
  news pages' event data uses it too; see `09-discovery.md`.
- **`build_ical_feed(stamp)`** renders `meetings.ics`, every meeting of both
  kinds, pipes it through
  `fold_ics`, and writes **bytes** so CRLF line endings survive on every
  platform. It also validates that `meeting_duration_minutes` is a positive
  integer.

Both take the date or time as a **parameter** rather than reading the clock
themselves, and so does `build_meetings_page(today)`, which needs the date to
split the calendar into upcoming and past. `build()` passes the real now; tests pass a frozen date. That's
simple dependency injection for time, the most common source of flaky tests.

## The build sequence

```mermaid
sequenceDiagram
    participant B as build()
    participant A as AssetManager
    participant P as page builders
    B->>A: clean output/, copy assets + CSS, pygments CSS
    B->>P: index, news, projects, members, about, content pages, learn
    B->>P: meetings.html calendar (today)
    B->>P: upcoming-talks.txt (today)
    B->>P: meetings.ics (now, UTC)
```

The output directory is wiped first, so every build is **from scratch**, with no
stale pages left over from deleted content.

## Observations and possible improvements

1. **Repeated banner envelope.** Six page methods repeat the same
   `build_page` + `resolve_banner({})` tail. F14 asks whether a helper is still
   worth having now that the envelope is this small.
2. **CWD-based root detection** is fragile for IDEs and automation. F16 proposes
   `Path(__file__).resolve().parent.parent`.
3. **The file is past the ~300-line guideline** (about 405 lines).
   `parse_learn_sections` is self-contained parsing logic and would sit better
   in its own module.
4. **`build/` isn't a package**, so modules import each other as top-level
   names via `sys.path` tricks. F12 covers making it a proper package.
