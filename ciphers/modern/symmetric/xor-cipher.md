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

{% hint style="info" %}
**It reads:** “c sub i is equal to p sub i XOR k sub i modulo n.”
{% endhint %}

The output is **hexadecimal**. Applying the same key again reverses it.

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$p_i$$ | Byte number $$i$$ of the message |
| $$k_{i \bmod n}$$ | Key byte used for it. The key has $$n$$ bytes and repeats |
| $$\oplus$$ | XOR: a result bit is 1 when the two bits differ |
| $$c_i$$ | Byte number $$i$$ of the ciphertext |

XOR undoes itself, so the same key decrypts:

$$
(p \oplus k) \oplus k = p
$$

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with the key `SECRET`**

| Letter | Bits | Key | Key bits | XOR | Hex |
| --- | --- | --- | --- | --- | --- |
| H | `01001000` | S | `01010011` | `00011011` | `1b` |
| E | `01000101` | E | `01000101` | `00000000` | `00` |
| L | `01001100` | C | `01000011` | `00001111` | `0f` |
| L | `01001100` | R | `01010010` | `00011110` | `1e` |
| O | `01001111` | E | `01000101` | `00001010` | `0a` |

The result is `1b000f1e0a`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** A repeating key is easy to recover. XOR is only unbreakable with a random key as long as the message that is never reused.
{% endhint %}
