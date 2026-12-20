---
description: "Commands, options and output formats of cipher-tool."
icon: terminal
---

# CLI reference

## Commands

| Command | Purpose |
| --- | --- |
| `cipher-tool list` | List the ciphers |
| `cipher-tool encrypt <cipher> <text>` | Encrypt text |
| `cipher-tool decrypt <cipher> <text>` | Decrypt text |
| `cipher-tool keygen <file>` | Create an RSA key pair (0.1.10) |

## Cipher options

| Option | Used by |
| --- | --- |
| `--shift N` | `caesar` |
| `--a N`, `--b N` | `affine` |
| `--rails N` | `railfence` |
| `--key TEXT` | `vigenere`, `beaufort`, `autokey`, `columnar`, `xor`, `aes`, `chacha20` |
| `--key-size N` | `rsa` |

## Options added in 0.1.10

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

| Option | Used by | Effect |
| --- | --- | --- |
| `--authenticated` | `aes`, `chacha20` | Detects tampering and derives the key with scrypt |
| `--no-pad` | `columnar` | Keeps spaces and adds no padding |
| `--public-key FILE` | `rsa` encrypt | Uses a public key file |
| `--private-key FILE` | `rsa` | Uses a private key file |
| `--json` | all commands | Prints JSON |

`keygen` also accepts `--key-size` (default 2048) and `--passphrase`.

## Examples

{% code title="Common commands" %}
```bash
cipher-tool encrypt vigenere "HELLO WORLD" --key "SECRET"
cipher-tool encrypt affine "HELLO" --a 5 --b 8
cipher-tool encrypt railfence "HELLO WORLD" --rails 3
cipher-tool encrypt xor "HELLO" --key "SECRET"
```
{% endcode %}

{% code title="Machine-readable output (0.1.10)" %}
```bash
cipher-tool list --json
cipher-tool encrypt caesar "HELLO" --shift 3 --json
# {"cipher": "caesar", "result": "KHOOR"}
```
{% endcode %}

Each [cipher page](ciphers-and-parameters.md) has its own examples.

## Output and exit codes

* Results print as `Encrypted: ...` or `Decrypted: ...` unless you pass `--json`.
* `xor` prints hexadecimal. `aes`, `chacha20` and `rsa` print base64.
* The exit code is `0` on success, `1` for a cipher error and `2` for invalid arguments.
* Errors go to standard error.

## Environment variables

| Variable | Purpose |
| --- | --- |
| `CIPHER_TOOL_PASSPHRASE` | Passphrase for a protected RSA key (0.1.10) |
