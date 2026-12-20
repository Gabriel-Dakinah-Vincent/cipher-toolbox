---
description: "Encrypt and decrypt your first message in a minute."
icon: bolt
---

# Quick start

{% stepper %}
{% step %}
### Install

```bash
pip install cipher-toolbox
```
{% endstep %}

{% step %}
### See the ciphers

```bash
cipher-tool list
```
{% endstep %}

{% step %}
### Encrypt and decrypt

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt caesar "HELLO WORLD" --shift 3
# Encrypted: KHOOR ZRUOG

cipher-tool decrypt caesar "KHOOR ZRUOG" --shift 3
# Decrypted: HELLO WORLD
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("caesar", "HELLO WORLD", shift=3)
print(ciphertext)  # KHOOR ZRUOG

print(decrypt("caesar", ciphertext, shift=3))  # HELLO WORLD
```
{% endtab %}
{% endtabs %}
{% endstep %}
{% endstepper %}

## Next steps

* Browse [all ciphers and their parameters](../reference/ciphers-and-parameters.md).
* Read the [CLI reference](../reference/cli-reference.md) or the [Python API](../reference/python-api.md).
* Connect an AI assistant with the [MCP server](../reference/mcp-server.md).
