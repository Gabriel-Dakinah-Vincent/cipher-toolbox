# Changelog

## 0.1.10 (unreleased)

### Added
- `server.json` for the MCP Registry, and a `cipher-toolbox` command that starts the MCP server (`uvx --with fastmcp cipher-toolbox`).
- `authenticated` option for AES (AES-256-GCM) and ChaCha20 (ChaCha20-Poly1305) with a scrypt-derived key. The default format is unchanged.
- `pad=False` / `--no-pad` for columnar transposition, so text round-trips exactly.
- `--json` output for the CLI.
- RSA key files: `cipher-tool keygen`, `--public-key` and `--private-key`, with optional passphrase protection, so the CLI can decrypt what it encrypted.
- `RSACipher` accepts `private_key_file`, `public_key_file` and `passphrase`.

### Fixed
- Corrected the contributing guide, install commands for zsh, and claims about test coverage and RSA key strength.
- The README lists the MCP server's 5 tools instead of 26 that did not exist.
- RSA honours a `key_size` requested after the first key in a process.
- `--key ""` on the CLI is rejected for keyed classical and XOR ciphers instead of using the default key.
- Autokey no longer crashes or fails to round-trip on text with spaces or punctuation.
- Classical ciphers pass non-ASCII letters through instead of corrupting them.
- An empty key raises `ValueError` for Vigenère, Beaufort, Autokey, Columnar and XOR.
- The wheel no longer installs a top-level `tests` package.
- Corrected example outputs in the README and tool names in the MCP prompts and docs.

### Changed
- The MCP server limits RSA `key_size` to 4096 bits.
- The MCP built-in help describes the authenticated, `pad` and key file options.
- The MCP `rsa_keygen` tool returns the private key only with `include_private_key=true`.
- Releases publish with PyPI Trusted Publishing.
- The MCP HTTP transport listens on `127.0.0.1` by default. Pass `--host` to accept remote connections.
