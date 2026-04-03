## Context

We have a working Flask app (`app.py`) with `fetch_and_group()` logic and a Jinja template (`templates/index.html`). The app works locally but requires a running server. We want to also deploy as a static GitHub Pages site, refreshed daily via cron.

## Goals / Non-Goals

**Goals:**
- Add static HTML generation that reuses existing fetch/group logic and template
- Deploy to GitHub Pages via `actions/deploy-pages` on a 24h cron
- Keep Flask working for local use
- Remove unreliable days_in_space from display

**Non-Goals:**
- Replacing Flask — it stays for local development
- Custom domain or HTTPS configuration
- Build caching or incremental generation
- Manual trigger UI (workflow_dispatch) — can add later if needed

## Decisions

### `generate.py` imports from `app.py`
The `fetch_and_group()` function stays in `app.py`. The new `generate.py` script imports it and uses Jinja2 standalone to render the template to a file. This avoids duplicating logic and keeps the Flask app as the single source of truth.

**Alternative considered:** Extract shared logic into a separate module. Unnecessary for two consumers — adds a file without adding clarity.

### Deploy via `actions/upload-pages-artifact` + `actions/deploy-pages`
Use GitHub's official Pages deployment actions. The workflow uploads the generated HTML as a pages artifact, then deploys it. No git commits to a `gh-pages` branch.

**Alternative considered:** Commit to `gh-pages` branch. Rejected — user already uses the artifact approach for another project and prefers clean git history.

### Cron schedule: once per day
Space crew changes happen rarely. Daily rebuilds are more than sufficient. Schedule: `cron: '0 6 * * *'` (06:00 UTC daily).

### Template shared between Flask and static generation
Both modes use `templates/index.html`. The `generate.py` script loads it via Jinja2's `FileSystemLoader` pointing at the same `templates/` directory.

## Risks / Trade-offs

- **External API down during cron run** → GitHub Pages serves the last successful build. The page goes stale but doesn't break.
- **GitHub Actions minutes** → One run per day is negligible against the free tier (2000 min/month).
- **Template divergence** → Since both modes share the same template, this can't happen.
