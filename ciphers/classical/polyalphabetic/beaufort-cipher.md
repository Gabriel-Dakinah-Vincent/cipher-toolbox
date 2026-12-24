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
**ⓘ It reads:** “E of x sub i is equal to k sub i minus x sub i, modulo 26.”
{% endhint %}

The same operation decrypts, so `encrypt` and `decrypt` give the same result.

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$i$$ | Variable | Position of the letter, counting letters only and starting at 0 |
| $$x_i$$, $$y_i$$ | Variable | Number of the message letter and of the encrypted letter at position $$i$$ |
| $$k_i$$ | Constant | Number of the key letter. The keyword repeats |
| $$E(x_i)$$ | Function | Encryption. Decryption is the same function |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
Here the letter is subtracted from the key, where Vigenère adds the key to the letter. Subtracting from the key twice returns the letter you started with:

$$
k_i - (k_i - x_i) = x_i
$$

{% hint style="info" %}
**ⓘ It reads:** “k sub i minus the quantity k sub i minus x sub i is equal to x sub i.”
{% endhint %}

A function that undoes itself is its own inverse. The same formula therefore encrypts and decrypts.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you apply Beaufort twice with the same keyword, **then** you get the original message back: $$E(E(x_i)) = x_i$$. So `encrypt` and `decrypt` are the same operation.
* **If** the keyword has $$n$$ letters, **then** there are $$26^n$$ possible keywords, as in [Vigenère](vigenere-cipher.md).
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

**Decrypt `DANZQ` with the same rule**

| $$i$$ | Letter | $$y_i$$ | Key | $$k_i$$ | $$k_i - y_i$$ | $$\bmod 26$$ | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | D | 3 | K | 10 | 7 | 7 | H |
| 1 | A | 0 | E | 4 | 4 | 4 | E |
| 2 | N | 13 | Y | 24 | 11 | 11 | L |
| 3 | Z | 25 | K | 10 | -15 | 11 | L |
| 4 | Q | 16 | E | 4 | -12 | 14 | O |

The result is `HELLO`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** It has the same repeating-key weakness as Vigenère.
{% endhint %}
