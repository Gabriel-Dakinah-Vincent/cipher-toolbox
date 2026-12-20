---
description: "All 12 ciphers with their parameters and output formats."
icon: table-list
---

# Ciphers and parameters

## At a glance

| Cipher | Name to use | Parameters (default) | Output |
| --- | --- | --- | --- |
| [Caesar](../ciphers/classical/substitution/caesar-cipher.md) | `caesar` | `shift` (3) | text |
| [Atbash](../ciphers/classical/substitution/atbash-cipher.md) | `atbash` | none | text |
| [Affine](../ciphers/classical/substitution/affine-cipher.md) | `affine` | `a` (5), `b` (8) | text |
| [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) | `vigenere` | `key` ("KEY") | text |
| [Beaufort](../ciphers/classical/polyalphabetic/beaufort-cipher.md) | `beaufort` | `key` ("KEY") | text |
| [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md) | `autokey` | `key` ("KEY") | text |
| [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) | `railfence` | `rails` (3) | text |
| [Columnar](../ciphers/classical/transposition/columnar-transposition.md) | `columnar` | `key` ("KEY"), `pad` (True) | text |
| [XOR](../ciphers/modern/symmetric/xor-cipher.md) | `xor` | `key` ("SECRET") | hex |
| [AES](../ciphers/modern/symmetric/aes-cipher.md) | `aes` | `key`, `authenticated` (False) | base64 |
| [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) | `chacha20` | `key`, `authenticated` (False) | base64 |
| [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) | `rsa` | `key_size` (2048), key files | base64 |

`pad`, `authenticated` and RSA key files are new in 0.1.10, which is [not yet on PyPI](../getting-started/installation.md#features-not-yet-on-pypi).

## Text handling

* Classical substitution and polyalphabetic ciphers change only letters and keep everything else. Since 0.1.10, letters outside A to Z are also left unchanged.
* Rail Fence reorders every character, including spaces.
* Columnar removes spaces and pads with `X` unless `pad=False`.
* AES, ChaCha20 and RSA produce different ciphertext on every run.
