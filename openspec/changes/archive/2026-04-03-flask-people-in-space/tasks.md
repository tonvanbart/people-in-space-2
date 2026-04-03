## 1. Project Setup

- [x] 1.1 Create `app.py` with Flask app initialization
- [x] 1.2 Add `requirements.txt` with `flask` and `requests`

## 2. Data Fetching and Grouping

- [x] 2.1 Implement function to fetch JSON from the external API
- [x] 2.2 Implement grouping logic: `iss: true` → "ISS" group, `iss: false` → spacecraft name group, ISS first

## 3. Template and Styling

- [x] 3.1 Create `templates/index.html` with Jinja template rendering spacecraft groups and astronaut cards (photo, name, country, days in space)
- [x] 3.2 Add inline CSS for card grid layout

## 4. Route

- [x] 4.1 Wire up the `/` route to fetch data, group it, and render the template
