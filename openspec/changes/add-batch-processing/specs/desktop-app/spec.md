## ADDED Requirements

### Requirement: Unified Input UI
The system SHALL provide a single interface for both single video and batch processing.

#### Scenario: Smart Input Logic
- **WHEN** the user inputs a URL into the main field
- **THEN** the system detects if it is a single video or a collection (Search/Playlist)
- **AND** routes to `process_video` or `process_batch` accordingly.

### Requirement: Batch Progress Display
The system SHALL display the progress of the overall batch operation.

#### Scenario: Batch Status
- **WHEN** a batch is running
- **THEN** the UI displays which video (index/total) is currently being processed
- **AND** shows the status of the current video (Download/Transcribe)
