---
description: "Vigenère where the key continues with the message itself."
icon: wand-magic-sparkles
---

# Autokey cipher

{% hint style="warning" %}
**Version 0.1.9** fails on text containing spaces or punctuation. This is fixed in 0.1.10.
{% endhint %}

## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"KEY"` | Starting keyword |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt autokey "HELLO" --key "KEY"
# Encrypted: RIJSS

cipher-tool decrypt autokey "RIJSS" --key "KEY"
# Decrypted: HELLO
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("autokey", "HELLO", key="KEY")
print(ciphertext)  # RIJSS

print(decrypt("autokey", ciphertext, key="KEY"))  # HELLO
```
{% endtab %}
{% endtabs %}

## How it works

The key stream is the keyword followed by the plaintext letters, so it never simply repeats. With the key `KEY` and the message `HELLO`, the key stream is `KEYHE`.

$$
E(x_i) = (x_i + k_i) \bmod 26 \qquad k_i = \begin{cases} w_i & i < m \\ x_{i - m} & i \geq m \end{cases}
$$

{% hint style="info" %}
**ⓘ It reads:** “E of x sub i is equal to x sub i plus k sub i, modulo 26.”

**ⓘ It reads:** “k sub i is equal to the keyword letter w sub i while i is less than m, and after that to the message letter m places back.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$i$$ | Variable | Position of the letter, starting at 0 |
| $$x_i$$, $$y_i$$ | Variable | Number of the message letter and of the encrypted letter at position $$i$$ |
| $$k_i$$ | Variable | Number of the key stream letter at position $$i$$ |
| $$w_i$$ | Constant | Number of the keyword letter at position $$i$$ |
| $$m$$ | Constant | Length of the keyword |
| $$E(x_i)$$, $$D(y_i)$$ | Function | Encryption and decryption |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
Decryption subtracts the key stream letter:

$$
D(y_i) = (y_i - k_i) \bmod 26
$$

{% hint style="info" %}
**ⓘ It reads:** “D of y sub i is equal to y sub i minus k sub i, modulo 26.”
{% endhint %}

The key stream is built from the letters you have already recovered. While decrypting, $$x_{i - m}$$ is a letter you have just recovered, not a letter of the message you started with:

$$
k_i = \begin{cases} w_i & i < m \\ x_{i - m} & i \geq m \end{cases}
$$

{% hint style="info" %}
**ⓘ It reads:** “k sub i is equal to w sub i when i is less than m, and to x sub i minus m when i is at least m.”
{% endhint %}

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** the receiver knows the keyword, **then** decrypting from left to right rebuilds the same key stream, because each recovered letter is the next key letter.
* **If** $$i < m$$, **then** the letter is encrypted exactly as in [Vigenère](vigenere-cipher.md). The first $$m$$ letters of the two ciphers are the same.
* **If** the keyword has $$m$$ letters, **then** there are $$26^m$$ possible keywords. The key stream does not repeat, but the keyword is still all the secret there is.
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with the key `KEY`**, so $$m = 3$$. The key stream is `KEYHE`.

| $$i$$ | Letter | $$x_i$$ | Key stream | $$k_i$$ | $$(x_i + k_i) \bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | H | 7 | K | 10 | 17 | R |
| 1 | E | 4 | E | 4 | 8 | I |
| 2 | L | 11 | Y | 24 | 9 | J |
| 3 | L | 11 | H | 7 | 18 | S |
| 4 | O | 14 | E | 4 | 18 | S |

The result is `RIJSS`.

**Decrypting:** each recovered letter extends the key stream. For the fourth letter, S is 18 and the first recovered letter H is 7, so $$(18 - 7) \bmod 26 = 11$$, which is L.

**Decrypt `RIJSS` with the key `KEY`.** The key stream starts as `KEY`, and each recovered letter is added to its end:

| $$i$$ | Letter | $$y_i$$ | Key stream | $$k_i$$ | $$y_i - k_i$$ | $$\bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | R | 17 | K | 10 | 7 | 7 | H |
| 1 | I | 8 | E | 4 | 4 | 4 | E |
| 2 | J | 9 | Y | 24 | -15 | 11 | L |
| 3 | S | 18 | H | 7 | 11 | 11 | L |
| 4 | S | 18 | E | 4 | 14 | 14 | O |

The key stream ends as `KEYHE`, the same as when encrypting, and the result is `HELLO`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The key stream is ordinary language, so guessed words and frequency analysis can recover it.
{% endhint %}
