## ADDED Requirements

### Requirement: Whisper Transcription
The system SHALL transcript audio segments into text using OpenAI's Whisper model.

#### Scenario: Transcribe Segments
- **WHEN** audio segments are available
- **THEN** the system loads the specified Whisper model (default: small)
- **AND** processes each segment sequentially
- **AND** compiles the text output to `outputs/{timestamp}.txt`

#### Scenario: Hardware Acceleration
- **WHEN** CUDA is available
- **THEN** Whisper loads the model on the GPU
- **ELSE** it falls back to CPU
