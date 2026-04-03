## ADDED Requirements

### Requirement: Cron-triggered workflow
The GitHub Actions workflow SHALL run on a daily cron schedule (once every 24 hours).

#### Scenario: Scheduled run
- **WHEN** the cron schedule triggers
- **THEN** the workflow runs `generate.py` and deploys the output to GitHub Pages

### Requirement: Deploy via actions/deploy-pages
The workflow SHALL use `actions/upload-pages-artifact` and `actions/deploy-pages` to publish the generated HTML to GitHub Pages.

#### Scenario: Successful deployment
- **WHEN** `generate.py` produces a static HTML file
- **THEN** the workflow uploads it as a pages artifact and deploys it to GitHub Pages

### Requirement: Install Python dependencies
The workflow SHALL install `requests` and `jinja2` before running `generate.py`.

#### Scenario: Dependencies available
- **WHEN** the generate step runs
- **THEN** `requests` and `jinja2` are installed and importable
