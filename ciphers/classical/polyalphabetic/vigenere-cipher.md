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
**It reads:** “E of x sub i is equal to x sub i plus k sub i, modulo 26.”
{% endhint %}

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$i$$ | Position of the letter, counting letters only and starting at 0 |
| $$x_i$$ | Number of the message letter at position $$i$$ |
| $$k_i$$ | Number of the key letter at position $$i$$. The keyword repeats |

Decryption subtracts the key. It reads “D of y sub i is equal to y sub i minus k sub i, modulo 26.”

$$
D(y_i) = (y_i - k_i) \bmod 26
$$

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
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
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The repeating key leaves patterns. Kasiski examination finds the key length, and frequency analysis finds the key.
{% endhint %}
