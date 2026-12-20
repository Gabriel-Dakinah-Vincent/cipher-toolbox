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

{% hint style="info" %}
**It reads:** “E of x is equal to a times x plus b, modulo 26.”

**It reads:** “D of y is equal to the inverse of a, times y minus b, modulo 26.”
{% endhint %}

`a` must have an inverse modulo 26, otherwise two letters would encrypt to the same one. Other values raise `ValueError`.

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$x$$, $$y$$ | A letter's number before and after encryption |
| $$a$$ | Multiplier. It must be coprime to 26: $$\gcd(a, 26) = 1$$ |
| $$b$$ | Shift |
| $$a^{-1}$$ | Modular inverse: the number with $$a \cdot a^{-1} \bmod 26 = 1$$ |

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with a = 5 and b = 8**

| Letter | $$x$$ | $$5x + 8$$ | $$\bmod 26$$ | Result |
| --- | --- | --- | --- | --- |
| H | 7 | 43 | 17 | R |
| E | 4 | 28 | 2 | C |
| L | 11 | 63 | 11 | L |
| L | 11 | 63 | 11 | L |
| O | 14 | 78 | 0 | A |

The result is `RCLLA`.

**Decrypt `R`:** the inverse of 5 is 21, because $$5 \cdot 21 = 105$$ and $$105 \bmod 26 = 1$$. R is 17, so $$21 \cdot (17 - 8) = 189$$ and $$189 \bmod 26 = 7$$, which is H.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** There are only 312 key combinations, and letter frequencies survive encryption.
{% endhint %}
