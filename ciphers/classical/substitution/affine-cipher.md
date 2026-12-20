---
description: "Multiply and then shift each letter."
icon: function
---

# Affine cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `a` | int | `5` | Multiplier, coprime to 26: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23 or 25 |
| `b` | int | `8` | Shift |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt affine "HELLO" --a 5 --b 8
# Encrypted: RCLLA

cipher-tool decrypt affine "RCLLA" --a 5 --b 8
# Decrypted: HELLO
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("affine", "HELLO", a=5, b=8)
print(ciphertext)  # RCLLA

print(decrypt("affine", ciphertext, a=5, b=8))  # HELLO
```
{% endtab %}
{% endtabs %}

## How it works

$$
E(x) = (a x + b) \bmod 26 \qquad D(y) = a^{-1}(y - b) \bmod 26
$$

`a` must have an inverse modulo 26, otherwise two letters would encrypt to the same one. Other values raise `ValueError`.

## Security

{% hint style="danger" %}
**Not secure.** There are only 312 key combinations, and letter frequencies survive encryption.
{% endhint %}
