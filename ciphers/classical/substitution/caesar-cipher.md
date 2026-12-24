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
**ⓘ It reads:** “E of x is equal to x plus shift, modulo 26.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$x$$ | Variable | Input: the letter's number, from A = 0 to Z = 25 |
| $$y$$ | Variable | The number of an encrypted letter, which is the input of decryption |
| $$shift$$ | Constant | How many places to move. Any whole number works and is reduced modulo 26, so a shift of 29 acts like 3 |
| $$\bmod 26$$ | Constant | The remainder after dividing by 26, which wraps Z back to A |
| $$E(x)$$ | Function | Output: the number of the encrypted letter |
| $$D(y)$$ | Function | Output: the number of the decrypted letter |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
This is a function. Once you have chosen `shift`, every input letter gives exactly one output letter.

Both the inputs and the outputs are the numbers 0 to 25, and every letter lands on a different letter. Such a function is a **bijection**, which is why it can be undone.

Decryption is the inverse function, which moves the same number of places back:

$$
D(y) = (y - shift) \bmod 26
$$

{% hint style="info" %}
**ⓘ It reads:** “D of y is equal to y minus shift, modulo 26.”
{% endhint %}

New to functions? Read [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you decrypt with the same shift you encrypted with, **then** you get the original letter back: $$D(E(x)) = x$$.
* **If** two shifts differ by a multiple of 26, **then** they give the same cipher. A shift of 29 acts like 3, and a shift of 0 or 26 leaves the text unchanged.
* **If** a character is not one of the 52 English letters, **then** it passes through unchanged. This keeps spaces, digits and punctuation.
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

**Decrypt `KHOOR` with a shift of 3**

| Letter | $$y$$ | $$y - 3$$ | $$(y - 3) \bmod 26$$ | Result |
| --- | --- | --- | --- | --- |
| K | 10 | 7 | 7 | H |
| H | 7 | 4 | 4 | E |
| O | 14 | 11 | 11 | L |
| O | 14 | 11 | 11 | L |
| R | 17 | 14 | 14 | O |

The result is `HELLO`, the message you started with.

**Wrapping before A:** C is 2, and $$(2 - 3) \bmod 26 = 25$$, which is Z.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** There are only 25 useful shifts, so an attacker can try them all by hand.
{% endhint %}
