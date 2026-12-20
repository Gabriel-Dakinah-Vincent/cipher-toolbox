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
**It reads:** “E of x is equal to 25 minus x.”
{% endhint %}

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$x$$ | Input: the letter's number, from A = 0 to Z = 25 |
| $$25$$ | The number of Z, the last letter |
| $$E(x)$$ | Output: the mirrored letter's number |

The function is its own inverse, so the same formula decrypts:

$$
E(E(x)) = 25 - (25 - x) = x
$$

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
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
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The mapping is fixed and public. Anyone who recognises it can read the message.
{% endhint %}
