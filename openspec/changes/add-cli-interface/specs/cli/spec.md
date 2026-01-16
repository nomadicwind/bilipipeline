## ADDED Requirements

### Requirement: Command Line Execution
The system SHALL provide a CLI entry point to execute the video processing pipeline.

#### Scenario: Basic Execution
- **WHEN** the user runs `python main.py <url>`
- **THEN** the system processes the video(s) found at the URL using default settings.

#### Scenario: Parameter Overrides
- **WHEN** the user provides flags like `--model`, `--cookie`, or `--output-dir`
- **THEN** the system applies these settings to the execution.

#### Scenario: Headless Mode
- **WHEN** the application is run via CLI
- **THEN** no GUI windows should be created.
- **AND** progress and errors should be logged to stdout/stderr.
