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
**ⓘ It reads:** “E of x is equal to a times x plus b, modulo 26.”

**ⓘ It reads:** “D of y is equal to the inverse of a, times y minus b, modulo 26.”
{% endhint %}

`a` must have an inverse modulo 26, otherwise two letters would encrypt to the same one. Other values raise `ValueError`.

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key. A *coefficient* is a number that multiplies a variable.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$x$$, $$y$$ | Variable | A letter's number before and after encryption |
| $$a$$ | Coefficient | Multiplier. It must be coprime to 26: $$\gcd(a, 26) = 1$$ |
| $$b$$ | Constant | Shift. Any whole number works and is reduced modulo 26 |
| $$a^{-1}$$ | Constant | Modular inverse: the number with $$a \cdot a^{-1} \bmod 26 = 1$$ |
| $$E(x)$$, $$D(y)$$ | Function | Encryption and decryption |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
This is a linear function, $$f(x) = a x + b$$, with slope $$a$$ and offset $$b$$. The $$\bmod 26$$ wraps the line back into the alphabet.

$$E$$ is a **bijection** exactly when $$\gcd(a, 26) = 1$$. Between 1 and 25 these are the 12 values $$a = 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25$$.

Decrypting means solving $$y = a x + b$$ for $$x$$. Subtract $$b$$ from both sides, then undo the multiplication with $$a^{-1}$$:

$$
y = a x + b \;\Rightarrow\; y - b = a x \;\Rightarrow\; a^{-1}(y - b) = x
$$

{% hint style="info" %}
**ⓘ It reads:** “y is equal to a x plus b, so y minus b is equal to a x, so a inverse times y minus b is equal to x.”
{% endhint %}

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** $$\gcd(a, 26) = 1$$, **then** $$D(E(x)) = x$$ for every letter.
* **If** $$\gcd(a, 26) \neq 1$$, **then** two letters give the same output and decryption is impossible. For $$a = 2$$ and $$b = 8$$, $$E(0) = E(13) = 8$$, because only 13 of the 26 values can ever appear as outputs. The library raises `ValueError` for such an `a`.
* **If** a message can be decrypted, **then** $$a$$ shares no factor with 26. This is the same rule read backwards.
* **If** you count the numbers from 1 to 26 that are multiples of 2 or of 13, **then** there are $$13 + 2 - 1 = 14$$ of them, so $$26 - 14 = 12$$ values of $$a$$ remain. With 26 choices for $$b$$ there are $$12 \times 26 = 312$$ keys.
* **If** $$a = 1$$, **then** Affine is a [Caesar cipher](caesar-cipher.md) with shift $$b$$.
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

**Decrypt `RCLLA`** the same way:

| Letter | $$y$$ | $$y - 8$$ | $$21(y - 8)$$ | $$\bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- |
| R | 17 | 9 | 189 | 7 | H |
| C | 2 | -6 | -126 | 4 | E |
| L | 11 | 3 | 63 | 11 | L |
| L | 11 | 3 | 63 | 11 | L |
| A | 0 | -8 | -168 | 14 | O |

The result is `HELLO`. A negative number is wrapped by adding 26 until it falls between 0 and 25, for example $$-126 + 130 = 4$$.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** There are only 312 key combinations, and letter frequencies survive encryption.
{% endhint %}
