# Change: Add Batch Processing

## Why
Users need to process multiple videos at once, specifically from Bilibili search results (SERP) or playlists, and group the results. Currently, the system only processes single videos manually.

## What Changes
- **New Capability**: `batch-processing` to handle URL extraction and sequential execution.
- **Desktop App**: specific UI elements for batch input (URL) and progress tracking.
- **Workflow**:
    1. User inputs a SERP/Playlist URL.
    2. System extracts video URLs.
    3. System runs the pipeline (Download -> Extract -> Transcribe) for each video sequentially.
    4. Outputs are grouped into a batch directory.

## Impact
- **Affected Specs**: `desktop-app` (UI changes).
- **New Specs**: `batch-processing`.
- **Dependencies**: Depends on `backfill-initial-specs` being applied first.
