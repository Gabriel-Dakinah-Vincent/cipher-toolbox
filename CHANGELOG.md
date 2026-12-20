# Changelog

## 0.1.10 (unreleased)

### Added
- RSA key files: `cipher-tool keygen`, `--public-key` and `--private-key`, with optional passphrase protection, so the CLI can decrypt what it encrypted.
- `RSACipher` accepts `private_key_file`, `public_key_file` and `passphrase`.

### Fixed
- Autokey no longer crashes or fails to round-trip on text with spaces or punctuation.
- Classical ciphers pass non-ASCII letters through instead of corrupting them.
- An empty key raises `ValueError` for Vigenere, Beaufort, Autokey, Columnar and XOR.
- The wheel no longer installs a top-level `tests` package.
- Corrected example outputs in the README and tool names in the MCP prompts and docs.

### Changed
- The MCP HTTP transport listens on `127.0.0.1` by default. Pass `--host` to accept remote connections.
