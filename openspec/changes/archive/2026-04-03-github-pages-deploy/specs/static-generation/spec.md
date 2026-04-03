## ADDED Requirements

### Requirement: Generate static HTML from template
The `generate.py` script SHALL import `fetch_and_group()` from `app.py`, render the shared Jinja template, and write the output to a static HTML file.

#### Scenario: Successful generation
- **WHEN** `python generate.py` is executed
- **THEN** a static HTML file is written containing the rendered astronaut page

### Requirement: Output file location
The script SHALL write the generated HTML to a configurable output path, defaulting to `_site/index.html`.

#### Scenario: Default output
- **WHEN** `generate.py` runs without arguments
- **THEN** the output is written to `_site/index.html`
