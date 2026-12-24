---
description: "Combine each byte of the text with a repeating key."
icon: circle-xmark
---

# XOR cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"SECRET"` | Repeats to the length of the text |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt xor "HELLO" --key "SECRET"
# Encrypted: 1b000f1e0a

cipher-tool decrypt xor "1b000f1e0a" --key "SECRET"
# Decrypted: HELLO
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("xor", "HELLO", key="SECRET")
print(ciphertext)  # 1b000f1e0a

print(decrypt("xor", ciphertext, key="SECRET"))  # HELLO
```
{% endtab %}
{% endtabs %}

## How it works

$$
c_i = p_i \oplus k_{i \bmod n}
$$

{% hint style="info" %}
**ⓘ It reads:** “c sub i is equal to p sub i XOR k sub i modulo n.”
{% endhint %}

The output is **hexadecimal**. Applying the same key again reverses it.

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key. An *operator* combines two values.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$p_i$$ | Variable | Byte number $$i$$ of the message |
| $$k_{i \bmod n}$$ | Constant | Key byte used for it. The key has $$n$$ bytes and repeats |
| $$\oplus$$ | Operator | XOR: a result bit is 1 when the two bits differ |
| $$c_i$$ | Variable | Byte number $$i$$ of the ciphertext |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
XOR works on one bit at a time. Its table is:

| $$A$$ | $$B$$ | $$A \oplus B$$ |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

XOR undoes itself, so the same key decrypts:

$$
(p \oplus k) \oplus k = p
$$

{% hint style="info" %}
**ⓘ It reads:** “p XOR k, XOR k again, is equal to p.”
{% endhint %}

Here is why, one step at a time:

$$
(p \oplus k) \oplus k = p \oplus (k \oplus k) = p \oplus 0 = p
$$

{% hint style="info" %}
**ⓘ It reads:** “p XOR k, XOR k, is equal to p XOR the quantity k XOR k, which is p XOR 0, which is p.”
{% endhint %}

1. The brackets can be moved, because XOR is associative.
2. A bit XOR itself is 0, because the two bits never differ.
3. XOR with 0 changes nothing.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you apply the same key twice, **then** you get the original message back: $$(p \oplus k) \oplus k = p$$. So `encrypt` and `decrypt` are the same operation, except that the output is written in hexadecimal.
* **If** a message byte equals its key byte, **then** the result byte is `00`, because $$p \oplus p = 0$$.
* **If** the message is longer than the key, **then** the key repeats. Two bytes that are $$n$$ places apart are XOR-ed with the same key byte.
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO` with the key `SECRET`**

| Letter | Bits | Key | Key bits | XOR | Hex |
| --- | --- | --- | --- | --- | --- |
| H | `01001000` | S | `01010011` | `00011011` | `1b` |
| E | `01000101` | E | `01000101` | `00000000` | `00` |
| L | `01001100` | C | `01000011` | `00001111` | `0f` |
| L | `01001100` | R | `01010010` | `00011110` | `1e` |
| O | `01001111` | E | `01000101` | `00001010` | `0a` |

The result is `1b000f1e0a`.

**Decrypt `1b000f1e0a` with the key `SECRET`** with the same steps:

| Hex | Bits | Key | Key bits | XOR | Letter |
| --- | --- | --- | --- | --- | --- |
| `1b` | `00011011` | S | `01010011` | `01001000` | H |
| `00` | `00000000` | E | `01000101` | `01000101` | E |
| `0f` | `00001111` | C | `01000011` | `01001100` | L |
| `1e` | `00011110` | R | `01010010` | `01001100` | L |
| `0a` | `00001010` | E | `01000101` | `01001111` | O |

The result is `HELLO`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** A repeating key is easy to recover. XOR is only unbreakable with a random key as long as the message that is never reused.
{% endhint %}
