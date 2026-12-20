---
description: "Shift every letter by a fixed number of places."
icon: rotate
---

# Caesar cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `shift` | int | `3` | Places to shift; taken modulo 26 |

## Example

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

## How it works

Each letter moves `shift` places along the alphabet and wraps from Z back to A. Case, spaces, digits and punctuation are kept.

$$
E(x) = (x + shift) \bmod 26
$$

## Security

{% hint style="danger" %}
**Not secure.** There are only 25 useful shifts, so an attacker can try them all by hand.
{% endhint %}
