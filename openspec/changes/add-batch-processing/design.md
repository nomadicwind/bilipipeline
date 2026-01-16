## Context
The current system handles single video processing via a GUI trigger. Batch processing requires automating this pipeline over a list of URLs extracted from a source page.

## Decisions

### 1. URL Extraction Strategy
- **Decision**: Use a lightweight parser (e.g., `requests` + `BeautifulSoup` or `re`) to extract video links from the provided SERP/Playlist URL.
- **Rationale**: `you-get` handles single video downloads well but might not expose a "list only" mode easily parseable for our custom pipeline. Custom parsing gives us more control over filtering.

### 2. Execution Flow
- **Decision**: Sequential processing (blocking loop in a background thread).
- **Rationale**: Video downloading and Whisper transcription are resource-intensive (Network & GPU/CPU). Parallel processing would likely crash the system or degrade performance significantly.

### 3. Output Organization
- **Decision**: Structuring outputs as `outputs/batch_{timestamp}_{name}/`.
- **Rationale**: Keeps batch results isolated. Each video's transcript and intermediate files should be contained or referenced clearly.

## Risks / Trade-offs
- **Risk**: Bilibili anti-scraping might block SERP parsing.
- **Mitigation**: Use proper headers/cookies if needed, or allow pasting a raw list of URLs as a fallback.
