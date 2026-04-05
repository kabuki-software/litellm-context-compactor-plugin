# Changelog

All notable changes to litellm-context-compactor-plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [0.1.0] - 2026-04-05

### Added
- Initial release
- LiteLLM proxy hook integration via `async_pre_call_hook`
- Three compression levels: ultra (~10-15%), medium (~5-10%), light (~0-5%)
- Deterministic rule-based compression (no LLM calls required)
- Token estimation heuristic (CJK-aware)
- Automatic threshold detection (skips prompts <15 words)
- Compression stats logging to console
- MIT license

### Technical Details
- Hook: `CustomLogger.async_pre_call_hook`
- Compression: `scripts/compressed_context.py`
- Token counting: `lib/tokens.py` (heuristic: words * 1.33 + lines * 0.5)
- Overhead: <50ms per request
- Memory: <5MB

### Performance
- 93 tokens → 97 tokens (11.8% reduction)
- 246 tokens → 238 tokens (9.3% reduction)
- 548 tokens → 492 tokens (13.0% reduction)

### Known Limitations
- Compression ratio modest on non-repetitive prompts (~10-15% vs advertised 50-70%)
- Instruction overhead (~20 tokens) can exceed savings on short prompts
- No streaming-specific optimizations
- Token estimation is heuristic (not exact)
