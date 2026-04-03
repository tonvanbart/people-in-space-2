## Context

Greenfield project — no existing code. We're building a minimal Flask web app that fetches astronaut data from a public JSON API and displays it as a grouped, visual page. This is a personal tool, not a production service.

The external data source (`corquaid.github.io`) returns a JSON object with a `people` array. Each person has a `spacecraft` field and an `iss` boolean. The `iss` flag determines whether someone is grouped under "ISS" or under their spacecraft name.

## Goals / Non-Goals

**Goals:**
- Single-file Flask app that fetches, groups, and displays astronaut data
- Visual card layout with photos, names, countries, and days in space
- ISS crew merged into one group regardless of arrival spacecraft

**Non-Goals:**
- Caching or persistence — fetch fresh on every request
- Error handling beyond what Flask provides by default
- Authentication, deployment, or production hardening
- JavaScript interactivity — server-rendered HTML only
- Mobile-responsive design

## Decisions

### Project structure: single `app.py` + one template
A single Python file with the Flask app and a `templates/` directory with one Jinja template. No package structure, no blueprints — this is a PoC.

**Alternative considered:** Separate modules for fetching/grouping logic. Rejected as unnecessary for this scope.

### Grouping logic: use the `iss` boolean, not spacecraft name
People with `iss: true` are grouped under "ISS" regardless of their `spacecraft` value (e.g., "Soyuz MS-28" and "Crew-12 Dragon" both map to "ISS"). People with `iss: false` are grouped by their `spacecraft` value directly.

**Alternative considered:** Group strictly by `spacecraft` field. Rejected because the user wants ISS crew shown as one group.

### Styling: inline `<style>` block in the template
Embed CSS directly in the HTML template. No external CSS files or frameworks.

**Alternative considered:** Separate CSS file via Flask's `static/` directory. Unnecessary complexity for a single-page PoC.

### HTTP client: `requests` library
Use `requests.get()` to fetch the JSON. Simple, well-known, no async needed.

## Risks / Trade-offs

- **External API unavailable** → App will show a server error. Acceptable for personal use — no mitigation needed for PoC.
- **External image URLs broken** → Some photos may not load. Browsers handle this gracefully (broken image icon). No mitigation needed.
- **No caching** → Every page load hits the external API. Fine for personal use with infrequent access.
