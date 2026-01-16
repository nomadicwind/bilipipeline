## ADDED Requirements

### Requirement: GUI Interface
The system SHALL provide a graphical user interface for interaction.

#### Scenario: Main Window
- **WHEN** the application starts
- **THEN** it displays a window with video link input, model selection, and control buttons

### Requirement: Asynchronous Processing
The system SHALL perform heavy tasks in the background to keep the UI responsive.

#### Scenario: Background Thread
- **WHEN** the user clicks "Download Video"
- **THEN** the download and transcription process runs in a separate thread
- **AND** progress or logs are displayed in the text area
