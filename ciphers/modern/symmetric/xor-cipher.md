---
description: "Combine each byte of the text with a repeating key."
icon: circle-xmark
---

# XOR cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"SECRET"` | Repeats to the length of the text |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt xor "HELLO" --key "SECRET"
# Encrypted: 1b000f1e0a

cipher-tool decrypt xor "1b000f1e0a" --key "SECRET"
# Decrypted: HELLO
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("xor", "HELLO", key="SECRET")
print(ciphertext)  # 1b000f1e0a

print(decrypt("xor", ciphertext, key="SECRET"))  # HELLO
```
{% endtab %}
{% endtabs %}

## How it works

$$
c_i = p_i \oplus k_{i \bmod n}
$$

The output is **hexadecimal**. Applying the same key again reverses it.

## Security

{% hint style="danger" %}
**Not secure.** A repeating key is easy to recover. XOR is only unbreakable with a random key as long as the message that is never reused.
{% endhint %}
