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

{% hint style="info" %}
**It reads:** “E of x is equal to x plus shift, modulo 26.”
{% endhint %}

{% tabs %}
{% tab title="Formula" %}
This is a function. Once you have chosen `shift`, every input letter gives exactly one output letter.

| Symbol | Meaning |
| --- | --- |
| $$x$$ | Input: the letter's number, from A = 0 to Z = 25 |
| $$shift$$ | How many places to move |
| $$\bmod 26$$ | The remainder after dividing by 26, which wraps Z back to A |
| $$E(x)$$ | Output: the number of the encrypted letter |

Decryption is the inverse function, which moves the same number of places back. It reads “D of y is equal to y minus shift, modulo 26.”

$$
D(y) = (y - shift) \bmod 26
$$

New to functions? Read [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with a shift of 3**

| Letter | $$x$$ | $$x + 3$$ | $$(x + 3) \bmod 26$$ | Result |
| --- | --- | --- | --- | --- |
| H | 7 | 10 | 10 | K |
| E | 4 | 7 | 7 | H |
| L | 11 | 14 | 14 | O |
| L | 11 | 14 | 14 | O |
| O | 14 | 17 | 17 | R |

The result is `KHOOR`.

**Wrapping past Z:** Z is 25, and $$(25 + 3) \bmod 26 = 2$$, which is C.

**Decrypting:** K is 10, and $$(10 - 3) \bmod 26 = 7$$, which is H. C is 2, and $$(2 - 3) \bmod 26 = 25$$, which is Z.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** There are only 25 useful shifts, so an attacker can try them all by hand.
{% endhint %}
