## ADDED Requirements

### Requirement: SERP and Space URL Extraction
The system SHALL extract individual video URLs from a Bilibili Search Result Page (SERP), Playlist, or User Space (Homepage) URL.

#### Scenario: Parse Search/Space Results
- **WHEN** a valid Bilibili search or space URL (e.g., `space.bilibili.com/UID`) is provided
- **THEN** the system parses the page content
- **AND** extracts a list of video BV identifiers/URLs

### Requirement: Sequential Batch Execution
The system SHALL process a list of videos sequentially through the download-transcribe pipeline.

#### Scenario: Process Batch
- **WHEN** a list of URLs is prepared
- **THEN** the system iterates through each URL
- **AND** executes the video acquisition, media processing, and transcription steps for each
- **AND** continues to the next video regardless of single-video failures (logging errors instead)

### Requirement: Batch Grouping
The system SHALL group the outputs of a batch execution.

#### Scenario: Group Outputs
- **WHEN** a batch process completes
- **THEN** all generated transcripts are located in a specific batch directory (e.g., `outputs/batch_{timestamp}/`)
