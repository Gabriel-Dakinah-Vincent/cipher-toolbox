---
description: "A Vigenère relative that subtracts the message from the key."
icon: arrows-rotate
---

# Beaufort cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"KEY"` | Keyword, letters recommended |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt beaufort "HELLO" --key "KEY"
# Encrypted: DANZQ

cipher-tool decrypt beaufort "DANZQ" --key "KEY"
# Decrypted: HELLO
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("beaufort", "HELLO", key="KEY")
print(ciphertext)  # DANZQ

print(decrypt("beaufort", ciphertext, key="KEY"))  # HELLO
```
{% endtab %}
{% endtabs %}

## How it works

$$
E(x_i) = (k_i - x_i) \bmod 26
$$

{% hint style="info" %}
**It reads:** “E of x sub i is equal to k sub i minus x sub i, modulo 26.”
{% endhint %}

The same operation decrypts, so `encrypt` and `decrypt` give the same result.

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$i$$ | Position of the letter, counting letters only and starting at 0 |
| $$x_i$$ | Number of the message letter |
| $$k_i$$ | Number of the key letter. The keyword repeats |

Subtracting from the key twice returns the letter you started with:

$$
k_i - (k_i - x_i) = x_i
$$

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with the key `KEY`**

| $$i$$ | Letter | $$x_i$$ | Key | $$k_i$$ | $$(k_i - x_i) \bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | H | 7 | K | 10 | 3 | D |
| 1 | E | 4 | E | 4 | 0 | A |
| 2 | L | 11 | Y | 24 | 13 | N |
| 3 | L | 11 | K | 10 | 25 | Z |
| 4 | O | 14 | E | 4 | 16 | Q |

The result is `DANZQ`. Running the same steps on `DANZQ` gives `HELLO`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** It has the same repeating-key weakness as Vigenère.
{% endhint %}
