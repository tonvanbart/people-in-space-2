## ADDED Requirements

### Requirement: Single index route
The Flask app SHALL serve a single route at `/` that renders the astronaut page.

#### Scenario: User visits root URL
- **WHEN** a user navigates to `/`
- **THEN** the system returns an HTML page showing all astronauts grouped by spacecraft

### Requirement: Display astronaut cards grouped by spacecraft
The page SHALL display astronaut cards organized under spacecraft group headings. Each group heading SHALL show the spacecraft/location name (e.g., "ISS", "Shenzhou 22"). The "ISS" group SHALL appear first.

#### Scenario: Multiple spacecraft groups rendered
- **WHEN** the data contains people on ISS, Shenzhou 22, and Artemis II Orion
- **THEN** the page shows three sections with headings "ISS", "Shenzhou 22", and "Artemis II Orion", with ISS first

### Requirement: Astronaut card content
Each astronaut card SHALL display: the astronaut's photo (from the `image` URL), their name, their country, and their days in space.

#### Scenario: Card displays all info
- **WHEN** an astronaut card is rendered
- **THEN** it shows the photo, name, country, and days in space

### Requirement: Card layout
Astronaut cards within each group SHALL be displayed in a horizontal flow (wrapping to new rows as needed), styled with minimal CSS embedded in the template.

#### Scenario: Cards wrap on narrow viewport
- **WHEN** more cards exist than fit in one row
- **THEN** cards wrap to the next row
