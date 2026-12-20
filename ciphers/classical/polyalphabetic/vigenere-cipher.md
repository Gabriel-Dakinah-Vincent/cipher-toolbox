---
description: "Shift each letter by an amount taken from a repeating keyword."
icon: key
---

# Vigenère cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"KEY"` | Keyword, letters recommended |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt vigenere "HELLO WORLD" --key "SECRET"
# Encrypted: ZINCS PGVNU

cipher-tool decrypt vigenere "ZINCS PGVNU" --key "SECRET"
# Decrypted: HELLO WORLD
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("vigenere", "HELLO WORLD", key="SECRET")
print(ciphertext)  # ZINCS PGVNU

print(decrypt("vigenere", ciphertext, key="SECRET"))  # HELLO WORLD
```
{% endtab %}
{% endtabs %}

## How it works

The keyword repeats along the letters of the message. Each key letter sets the shift for one message letter. Spaces and punctuation do not use up key letters.

$$
E(x_i) = (x_i + k_i) \bmod 26
$$

## Security

{% hint style="danger" %}
**Not secure.** The repeating key leaves patterns. Kasiski examination finds the key length, and frequency analysis finds the key.
{% endhint %}
