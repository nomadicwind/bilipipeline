## ADDED Requirements

### Requirement: Video Download
The system SHALL download videos from Bilibili using a BV identifier.

#### Scenario: Successful Download
- **WHEN** a valid BV ID is provided
- **THEN** the system invokes `you-get` to download the video
- **AND** saves it to `bilibili_video/{BV_ID}`
- **AND** cleans up auxiliary files (XML)
