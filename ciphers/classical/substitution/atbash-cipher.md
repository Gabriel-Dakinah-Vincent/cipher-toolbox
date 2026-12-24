---
description: "Mirror the alphabet: A becomes Z, B becomes Y."
icon: right-left
---

# Atbash cipher


## Parameters

This cipher takes no parameters.

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt atbash "HELLO WORLD"
# Encrypted: SVOOL DLIOW

cipher-tool decrypt atbash "SVOOL DLIOW"
# Decrypted: HELLO WORLD
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("atbash", "HELLO WORLD")
print(ciphertext)  # SVOOL DLIOW

print(decrypt("atbash", ciphertext))  # HELLO WORLD
```
{% endtab %}
{% endtabs %}

## How it works

Each letter is replaced by its mirror image in the alphabet. There is no key, and running it twice returns the original text.

$$
E(x) = 25 - x
$$

{% hint style="info" %}
**ⓘ It reads:** “E of x is equal to 25 minus x.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$x$$ | Variable | Input: the letter's number, from A = 0 to Z = 25 |
| $$25$$ | Constant | The number of Z, the last letter |
| $$E(x)$$ | Function | Output: the mirrored letter's number |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
This is a function with no key. The inputs and the outputs are the numbers 0 to 25, and every letter lands on a different letter, so it is a **bijection**.

The function is its own inverse, so the same formula decrypts:

$$
E(E(x)) = 25 - (25 - x) = x
$$

{% hint style="info" %}
**ⓘ It reads:** “E of E of x is equal to 25 minus the quantity 25 minus x, which is x.”
{% endhint %}

It is also a linear function, $$E(x) = -x + 25$$, with slope $$-1$$ and offset $$25$$.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you apply Atbash twice, **then** you get the original text back, so encrypting and decrypting are the same operation: $$E(E(x)) = x$$.
* **If** $$x$$ is a letter, **then** $$E(x) \neq x$$. The equation $$25 - x = x$$ has no whole-number solution, so no letter is mapped to itself.
* **If** you use the [Affine cipher](affine-cipher.md) with $$a = 25$$ and $$b = 25$$, **then** it gives the same result as Atbash.
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO`**

| Letter | $$x$$ | $$25 - x$$ | Value | Result |
| --- | --- | --- | --- | --- |
| H | 7 | 25 - 7 | 18 | S |
| E | 4 | 25 - 4 | 21 | V |
| L | 11 | 25 - 11 | 14 | O |
| L | 11 | 25 - 11 | 14 | O |
| O | 14 | 25 - 14 | 11 | L |

The result is `SVOOL`. Applying the rule to `SVOOL` gives `HELLO` again.

**Decrypt `SVOOL`** with the same rule:

| Letter | $$y$$ | $$25 - y$$ | Value | Result |
| --- | --- | --- | --- | --- |
| S | 18 | 25 - 18 | 7 | H |
| V | 21 | 25 - 21 | 4 | E |
| O | 14 | 25 - 14 | 11 | L |
| O | 14 | 25 - 14 | 11 | L |
| L | 11 | 25 - 11 | 14 | O |

The result is `HELLO`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The mapping is fixed and public. Anyone who recognises it can read the message.
{% endhint %}
