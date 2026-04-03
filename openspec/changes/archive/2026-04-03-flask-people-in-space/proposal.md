## Why

Build a personal Flask web app that displays who is currently in space, with photos, grouped by spacecraft. The data source is a public JSON API at `https://corquaid.github.io/international-space-station-APIs/JSON/people-in-space.json`. This is a proof-of-concept to visualize space crew data in a more human-friendly way than raw JSON.

## What Changes

- Add a Flask web application with a single route (`/`) that fetches crew data from the external JSON API
- Parse and group astronauts by spacecraft — crew with `iss: true` are grouped under "ISS", others under their spacecraft name
- Render an HTML page showing photo cards for each astronaut (photo, name, country, days in space), organized by spacecraft group
- Include minimal CSS styling for a presentable card layout

## Capabilities

### New Capabilities
- `data-fetching`: Fetch and parse astronaut JSON data from the external API, grouping people by spacecraft
- `web-display`: Flask route and Jinja template rendering astronaut cards grouped by spacecraft

### Modified Capabilities

None — this is a greenfield project.

## Impact

- New Python dependencies: `flask`, `requests`
- No existing code affected (greenfield project)
- Depends on external API availability at runtime
