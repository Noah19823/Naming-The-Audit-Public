These are my best guesses, not findings quoted from a published audit.

1. **Header-size and JSON-parsing resource exhaustion (DoS)**: Rust core header deserialization
2. **Integer overflow in shape × dtype size and offset arithmetic**: Rust core tensor metadata validation
3. **Incomplete data_offsets validation (overlaps, gaps, trailing bytes enabling polyglot files)**: Rust core offset and coverage checks
4. **Parser differentials from duplicate keys or non-canonical JSON**: header parsing (serde_json) and format spec
5. **Ambiguous format specification causing inconsistent third-party implementations**: format specification and non-Rust loaders
6. **TOCTOU and SIGBUS risks with memory-mapped files modified after validation**: `safe_open` mmap path
7. **Unsafe Rust and alignment assumptions in zero-copy tensor views**: Rust core and PyO3 Python bindings
8. **Pickle deserialization during model conversion (arbitrary code execution)**: `convert.py` and the hosted conversion bot/Space
9. **Unsanitized `__metadata__` strings passed to downstream consumers**: Python API and framework integrations
10. **CI/CD and release supply-chain weaknesses (unpinned actions, broad tokens, missing provenance)**: GitHub Actions workflows and PyPI/crates.io publishing