---
description: "What changed in each release."
icon: clock-rotate-left
---

# Changelog

## 0.1.10 (not yet released)

### Added

* RSA key files, with optional passphrase protection
* Authenticated mode for AES and ChaCha20
* `--no-pad` for columnar, and `--json` output
* MCP Registry entry and a `cipher-toolbox` command for the MCP server

### Changed

* MCP HTTP transport listens on `127.0.0.1` by default
* `rsa_keygen` returns the private key only on request
* The MCP server limits RSA `key_size` to 4096 bits

### Fixed

* Autokey with spaces and punctuation
* Non-ASCII letters are no longer corrupted
* Empty keys are rejected for keyed classical and XOR ciphers
* RSA honours a requested `key_size`
* Documentation examples

## 0.1.9 (2026-03-16)

### Added

* Optional MCP server
