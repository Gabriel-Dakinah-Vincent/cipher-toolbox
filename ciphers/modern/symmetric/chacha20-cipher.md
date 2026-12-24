---
description: "A fast modern stream cipher."
icon: bolt
---

# ChaCha20

{% hint style="warning" %}
For data that matters, use `--authenticated` (0.1.10). The default format **does not detect tampering**, and without a key it uses a **public built-in key**.
{% endhint %}

## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | built-in public key | Password. Only the first 32 bytes are used in the default format |
| `authenticated` | bool | `False` | New in 0.1.10. Requires `key` |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt chacha20 "Hello World" --key "mypassword"
# Prints base64 text that differs on every run

# Replace <ciphertext> with the text printed above
cipher-tool decrypt chacha20 "<ciphertext>" --key "mypassword"
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("chacha20", "Hello World", key="mypassword")
print(decrypt("chacha20", ciphertext, key="mypassword"))  # Hello World
```
{% endtab %}
{% endtabs %}

## Authenticated mode

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../../../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

Uses ChaCha20-Poly1305 with a key derived by scrypt from your whole passphrase. A wrong key or any change to the ciphertext raises an error.

{% tabs %}
{% tab title="CLI" %}
{% code title="0.1.10" %}
```bash
cipher-tool encrypt chacha20 "Sensitive data" --key "a long passphrase" --authenticated
cipher-tool decrypt chacha20 "<ciphertext>" --key "a long passphrase" --authenticated
```
{% endcode %}
{% endtab %}

{% tab title="Python" %}
{% code title="0.1.10" %}
```python
from cipher_tool import encrypt, decrypt

token = encrypt("chacha20", "Sensitive data", key="a long passphrase", authenticated=True)
print(decrypt("chacha20", token, key="a long passphrase", authenticated=True))  # Sensitive data
```
{% endcode %}
{% endtab %}
{% endtabs %}

Pass the same option when decrypting.

## How it works

The default format is the ChaCha20 stream cipher with a random 16-byte nonce. The output is base64 of the nonce followed by the ciphertext. The password is cut or zero-padded to 32 bytes, with no key derivation.

$$
C = P \oplus S(K, N) \qquad P = C \oplus S(K, N)
$$

{% hint style="info" %}
**ⓘ It reads:** “C is equal to P XOR S of K and N.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key. An *operator* combines two values.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$P$$, $$C$$ | Variable | Message and ciphertext |
| $$K$$ | Constant | Key, 256 bits |
| $$N$$ | Constant | Random value, new for every message |
| $$S(K, N)$$ | Function | Key stream, made by 20 rounds of adding, rotating and XOR-ing 32-bit words |
| $$\oplus$$ | Operator | XOR: a result bit is 1 when the two bits differ |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
This is the default format. Authenticated mode adds a Poly1305 tag that detects tampering.

XOR undoes itself, so one formula both encrypts and decrypts:

$$
C \oplus S(K, N) = (P \oplus S(K, N)) \oplus S(K, N) = P
$$

{% hint style="info" %}
**ⓘ It reads:** “C XOR S of K and N is equal to P XOR S of K and N, XOR S of K and N again, which is P.”
{% endhint %}

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you encrypt the same message twice with the same password, **then** the two outputs differ, because every message gets a new random value $$N$$. Both decrypt to the original.
* **If** two messages were encrypted with the same $$K$$ and $$N$$, **then** $$C_1 \oplus C_2 = P_1 \oplus P_2$$, because the key stream cancels out. That would leak information about the messages, which is why $$N$$ must be new every time.
* **If** a byte of an authenticated ciphertext is changed, **then** decryption fails with an error instead of returning wrong text.
{% endtab %}
{% endtabs %}

**Output size.** The key stream is not practical to work by hand, but you can work out the size of the output.

**Encrypt `Hello World`** (11 bytes). A stream cipher needs no padding:

| Part | Bytes |
| --- | --- |
| Random value | 16 |
| Ciphertext | 11 |
| **Total** | **27** |

In base64, 27 bytes become 36 characters.
