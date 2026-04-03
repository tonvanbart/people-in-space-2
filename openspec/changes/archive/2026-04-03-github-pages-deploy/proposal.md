## Why

The Flask app requires a running server to view who's in space. By adding static HTML generation and a GitHub Actions cron workflow, the page can be hosted on GitHub Pages for free — always available, no server needed, refreshed daily.

## What Changes

- Add a `generate.py` script that renders the Jinja template to a static `index.html` file, reusing the existing fetch/group logic from `app.py`
- Add a GitHub Actions workflow (`.github/workflows/deploy.yml`) that runs `generate.py` on a 24-hour cron schedule and deploys to GitHub Pages using `actions/deploy-pages`
- Remove `days_in_space` from astronaut cards (unreliable data — often shows 0)
- Keep Flask app functional for local use

## Capabilities

### New Capabilities
- `static-generation`: Script to render the Jinja template to a static HTML file using the shared fetch/group logic
- `github-actions-deploy`: GitHub Actions workflow with 24h cron schedule, deploying to GitHub Pages via `actions/deploy-pages`

### Modified Capabilities
- `web-display`: Remove days in space from astronaut card display

## Impact

- New file: `generate.py`
- New file: `.github/workflows/deploy.yml`
- Modified: `templates/index.html` (remove days_in_space)
- New dependency: `jinja2` (standalone, already a Flask transitive dep)
- Requires GitHub repo settings: Pages source set to "GitHub Actions"
