## ADDED Requirements

### Requirement: Fetch astronaut data from external API
The system SHALL fetch JSON data from `https://corquaid.github.io/international-space-station-APIs/JSON/people-in-space.json` on each request to the index route.

#### Scenario: Successful fetch
- **WHEN** a request is made to the index route
- **THEN** the system fetches the JSON from the external API and parses the `people` array

### Requirement: Group people by spacecraft
The system SHALL group astronauts by their location. People with `iss: true` SHALL be grouped under the key "ISS". People with `iss: false` SHALL be grouped under their `spacecraft` field value.

#### Scenario: ISS crew from different spacecraft
- **WHEN** the JSON contains people with `iss: true` on different spacecraft (e.g., "Soyuz MS-28" and "Crew-12 Dragon")
- **THEN** all of them appear in a single "ISS" group

#### Scenario: Non-ISS crew
- **WHEN** the JSON contains people with `iss: false` and `spacecraft: "Shenzhou 22"`
- **THEN** they appear in a group named "Shenzhou 22"

### Requirement: Extract display fields per astronaut
The system SHALL extract the following fields for each astronaut: `name`, `country`, `days_in_space`, and `image` (photo URL).

#### Scenario: All display fields available
- **WHEN** an astronaut entry contains all four fields
- **THEN** all four values are available for rendering
