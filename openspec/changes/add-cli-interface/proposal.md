# Change: Add CLI Interface

## Why
Users need to run the application in headless environments (e.g., servers, automated pipelines) where a GUI is not available. Currently, `window.py` requires a display, and `main.py` is a rudimentary interactive script not suitable for automation.

## What Changes
- **New Capability**: `cli-interface` to handle command-line arguments.
- **Entry Point**: A proper `if __name__ == "__main__":` block or new entry script using `argparse`.
- **Workflow**:
    1. User runs `python main.py <url> [options]`.
    2. System parses arguments (URL, model size, output dir, batch mode).
    3. System executes the pipeline without GUI dependencies.

## Impact
- **Affected Specs**: None (New capability).
- **New Specs**: `cli-interface`.
- **Dependencies**: Depends on core logic in `utils` and `batch_manager`.
