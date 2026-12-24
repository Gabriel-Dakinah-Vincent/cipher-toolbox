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

{% hint style="info" %}
**ⓘ It reads:** “E of x sub i is equal to x sub i plus k sub i, modulo 26.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$i$$ | Variable | Position of the letter, counting letters only and starting at 0 |
| $$x_i$$, $$y_i$$ | Variable | Number of the message letter and of the encrypted letter at position $$i$$ |
| $$k_i$$ | Constant | Number of the key letter at position $$i$$. The keyword repeats |
| $$n$$ | Constant | Length of the keyword |
| $$E(x_i)$$, $$D(y_i)$$ | Function | Encryption and decryption |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
The key letter for position $$i$$ comes from the keyword, which repeats:

$$
k_i = key_{i \bmod n}
$$

{% hint style="info" %}
**ⓘ It reads:** “k sub i is equal to the key letter at position i modulo n.”
{% endhint %}

Decryption subtracts the key:

$$
D(y_i) = (y_i - k_i) \bmod 26
$$

{% hint style="info" %}
**ⓘ It reads:** “D of y sub i is equal to y sub i minus k sub i, modulo 26.”
{% endhint %}

Each position uses one fixed shift, so every single step is a [Caesar](../substitution/caesar-cipher.md) step and a bijection.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you decrypt with the same keyword, **then** you get the original message back: $$D(E(x_i)) = x_i$$.
* **If** the keyword has one letter, **then** Vigenère is a Caesar cipher. The key `D` gives a shift of 3.
* **If** the keyword has $$n$$ letters, **then** there are $$26^n$$ possible keywords, by the rule of product. For example $$26^3 = 17{,}576$$ and $$26^6 = 308{,}915{,}776$$.
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with the key `SECRET`**

| $$i$$ | Letter | $$x_i$$ | Key | $$k_i$$ | $$(x_i + k_i) \bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | H | 7 | S | 18 | 25 | Z |
| 1 | E | 4 | E | 4 | 8 | I |
| 2 | L | 11 | C | 2 | 13 | N |
| 3 | L | 11 | R | 17 | 2 | C |
| 4 | O | 14 | E | 4 | 18 | S |

The result is `ZINCS`.

**Decrypt the fourth letter:** C is 2 and R is 17, so $$(2 - 17) \bmod 26 = 11$$, which is L.

**Decrypt `ZINCS` with the key `SECRET`**

| $$i$$ | Letter | $$y_i$$ | Key | $$k_i$$ | $$y_i - k_i$$ | $$\bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Z | 25 | S | 18 | 7 | 7 | H |
| 1 | I | 8 | E | 4 | 4 | 4 | E |
| 2 | N | 13 | C | 2 | 11 | 11 | L |
| 3 | C | 2 | R | 17 | -15 | 11 | L |
| 4 | S | 18 | E | 4 | 14 | 14 | O |

The result is `HELLO`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The repeating key leaves patterns. Kasiski examination finds the key length, and frequency analysis finds the key.
{% endhint %}
