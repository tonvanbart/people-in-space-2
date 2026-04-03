## 1. Template Update

- [x] 1.1 Remove days_in_space from `templates/index.html`

## 2. Static Generation

- [x] 2.1 Create `generate.py` that imports `fetch_and_group()` from `app.py`, renders the template with Jinja2 standalone, and writes output to `_site/index.html`

## 3. GitHub Actions Workflow

- [x] 3.1 Create `.github/workflows/deploy.yml` with daily cron schedule (`0 6 * * *`)
- [x] 3.2 Add workflow steps: checkout, setup Python, install dependencies (`requests`, `jinja2`), run `generate.py`
- [x] 3.3 Add workflow steps: `actions/upload-pages-artifact` for `_site/` directory, then `actions/deploy-pages`

## 4. Cleanup

- [x] 4.1 Add `_site/` to `.gitignore`
