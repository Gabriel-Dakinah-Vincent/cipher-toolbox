# Changelog

## 0.1.10 (unreleased)

### Fixed
- Autokey no longer crashes or fails to round-trip on text with spaces or punctuation.
- Classical ciphers pass non-ASCII letters through instead of corrupting them.
- An empty key raises `ValueError` for Vigenere, Beaufort, Autokey, Columnar and XOR.
- The wheel no longer installs a top-level `tests` package.
- Corrected example outputs in the README and tool names in the MCP prompts and docs.

### Changed
- The MCP HTTP transport listens on `127.0.0.1` by default. Pass `--host` to accept remote connections.
