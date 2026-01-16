## ADDED Requirements

### Requirement: Audio Extraction
The system SHALL extract audio from downloaded video files.

#### Scenario: Extract MP3
- **WHEN** a video file is downloaded
- **THEN** the system uses `moviepy` to extract the audio track
- **AND** saves it as an MP3 file in `audio/conv/`

### Requirement: Audio Slicing
The system SHALL split long audio files into smaller chunks for processing.

#### Scenario: Split by Duration
- **WHEN** an MP3 file is processed
- **THEN** it is split into 45-second segments
- **AND** segments are saved in `audio/slice/{timestamp}/`
