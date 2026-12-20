---
description: "Public-key encryption with RSA-OAEP and SHA-256."
icon: user-lock
---

# RSA

{% hint style="warning" %}
Without a key file, the key pair lasts only as long as the Python process. The CLI **cannot decrypt** what an earlier run encrypted.
{% endhint %}

## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key_size` | int | `2048` | Bits, at least 1024. Use 2048 or more |
| `private_key_file` | str | none | New in 0.1.10. Encrypts and decrypts |
| `public_key_file` | str | none | New in 0.1.10. Encrypts only |
| `passphrase` | str | none | New in 0.1.10. Unlocks a protected private key |

## Example

Within one Python process:

```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("rsa", "HELLO")
print(decrypt("rsa", ciphertext))  # HELLO
```

## Key files

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../../../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

{% stepper %}
{% step %}
### Create a key pair

{% code title="0.1.10" %}
```bash
cipher-tool keygen rsa_key.pem
```
{% endcode %}

This writes `rsa_key.pem` (private) and `rsa_key.pem.pub` (public). Existing files are never overwritten.
{% endstep %}

{% step %}
### Encrypt with the public key

{% code title="0.1.10" %}
```bash
cipher-tool encrypt rsa "HELLO" --public-key rsa_key.pem.pub
```
{% endcode %}
{% endstep %}

{% step %}
### Decrypt with the private key

{% code title="0.1.10" %}
```bash
cipher-tool decrypt rsa "<ciphertext>" --private-key rsa_key.pem
```
{% endcode %}
{% endstep %}
{% endstepper %}

Add `--passphrase` to `keygen` to protect the private key. You are prompted for the passphrase, or it is read from `CIPHER_TOOL_PASSPHRASE`.

{% hint style="danger" %}
Keep the private key secret and never commit it to version control. It is created readable only by you, except on Windows, where this is not enforced.
{% endhint %}

## How it works

Text is encrypted with RSA-OAEP. Long messages are split into blocks, and the output is base64 of a block count followed by the blocks.
