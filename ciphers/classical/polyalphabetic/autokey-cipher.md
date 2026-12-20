---
description: "Vigenère where the key continues with the message itself."
icon: wand-magic-sparkles
---

# Autokey cipher

{% hint style="warning" %}
**Version 0.1.9** fails on text containing spaces or punctuation. This is fixed in 0.1.10.
{% endhint %}

## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"KEY"` | Starting keyword |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt autokey "HELLO" --key "KEY"
# Encrypted: RIJSS

cipher-tool decrypt autokey "RIJSS" --key "KEY"
# Decrypted: HELLO
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("autokey", "HELLO", key="KEY")
print(ciphertext)  # RIJSS

print(decrypt("autokey", ciphertext, key="KEY"))  # HELLO
```
{% endtab %}
{% endtabs %}

## How it works

The key stream is the keyword followed by the plaintext letters, so it never simply repeats. With the key `KEY` and the message `HELLO`, the key stream is `KEYHE`.

## Security

{% hint style="danger" %}
**Not secure.** The key stream is ordinary language, so guessed words and frequency analysis can recover it.
{% endhint %}
