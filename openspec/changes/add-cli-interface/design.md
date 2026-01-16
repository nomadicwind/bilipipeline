# Design: CLI Interface

## Context
The project logic is decoupled from the GUI (`window.py`), allowing re-use of `utils`, `speech2text`, and `batch_manager`. We need a standard CLI entry point.

## Decisions

### 1. Argument Parsing
- **Decision**: Use `argparse` standard library.
- **Rationale**: Built-in, robust, and standard for Python CLIs.

### 2. Entry Point
- **Decision**: Refactor `main.py` to be the CLI entry point.
- **Rationale**: `main.py` is currently a test script. repurposing it makes sense as it's the intuitive entry point.

### 3. Unified Logic
- **Decision**: Re-use `BatchManager` logic for both single and batch processing if possible, or keep the simple `process_video` vs `process_batch` distinction.
- **Refinement**: Since `BatchManager` is robust, the CLI should leverage it for consistency. Single video can be treated as a batch of size 1, or handled via the unified `extract_urls` logic we just added.

## Risks / Trade-offs
- **Risk**: Dependencies on GUI libraries in `utils.py` or others.
- **Mitigation**: Ensure `import ttkbootstrap` is only in `window.py`. (Verified: `window.py` imports it, other modules seem clean except for `window.py` dependencies).

## Interfaces
```bash
python main.py <URL> --model small --cookie "SESSDATA=..."
```
