---
description: "Advanced Encryption Standard with a 256-bit key."
icon: lock
---

# AES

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
cipher-tool encrypt aes "Hello World" --key "mypassword"
# Prints base64 text that differs on every run

# Replace <ciphertext> with the text printed above
cipher-tool decrypt aes "<ciphertext>" --key "mypassword"
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("aes", "Hello World", key="mypassword")
print(decrypt("aes", ciphertext, key="mypassword"))  # Hello World
```
{% endtab %}
{% endtabs %}

## Authenticated mode

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../../../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

Uses AES-256-GCM with a key derived by scrypt from your whole passphrase. A wrong key or any change to the ciphertext raises an error.

{% tabs %}
{% tab title="CLI" %}
{% code title="0.1.10" %}
```bash
cipher-tool encrypt aes "Sensitive data" --key "a long passphrase" --authenticated
cipher-tool decrypt aes "<ciphertext>" --key "a long passphrase" --authenticated
```
{% endcode %}
{% endtab %}

{% tab title="Python" %}
{% code title="0.1.10" %}
```python
from cipher_tool import encrypt, decrypt

token = encrypt("aes", "Sensitive data", key="a long passphrase", authenticated=True)
print(decrypt("aes", token, key="a long passphrase", authenticated=True))  # Sensitive data
```
{% endcode %}
{% endtab %}
{% endtabs %}

Pass the same option when decrypting.

## How it works

The default format is AES-256 in CBC mode with PKCS7 padding and a random IV. The output is base64 of the IV followed by the ciphertext. The password is cut or zero-padded to 32 bytes, with no key derivation.

$$
C_i = E_K(P_i \oplus C_{i-1}) \qquad C_0 = IV
$$

{% hint style="info" %}
**ⓘ It reads:** “C sub i is equal to E, using the key K, of P sub i XOR C sub i minus 1.”

**ⓘ It reads:** “C sub 0 is equal to the IV.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key. An *operator* combines two values.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$P_i$$ | Variable | Message block number $$i$$, 16 bytes |
| $$C_i$$ | Variable | Ciphertext block number $$i$$ |
| $$K$$ | Constant | The key, 32 bytes |
| $$E_K$$, $$D_K$$ | Function | AES with key $$K$$ and its inverse. $$E_K$$ is 14 rounds of substituting, moving and mixing bytes |
| $$IV$$ | Constant | Random starting block, new for every message |
| $$\oplus$$ | Operator | XOR: a result bit is 1 when the two bits differ |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
This is the default CBC format. Authenticated mode uses AES-GCM, which works differently and also checks for tampering.

For each key, $$E_K$$ is a **bijection** on 16-byte blocks, so it has an inverse $$D_K$$. Decrypting reverses the chaining:

$$
P_i = D_K(C_i) \oplus C_{i-1} \qquad C_0 = IV
$$

{% hint style="info" %}
**ⓘ It reads:** “P sub i is equal to D, using the key K, of C sub i XOR C sub i minus 1.”
{% endhint %}

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** you encrypt the same message twice with the same password, **then** the two outputs differ, because every message gets a new random $$IV$$. Both decrypt to the original.
* **If** the password is longer than 32 bytes, **then** only the first 32 bytes count in the default format.
* **If** a byte of an authenticated ciphertext is changed, **then** decryption fails with an error instead of returning wrong text.
{% endtab %}
{% endtabs %}

**Output size.** AES is not practical to work by hand, but you can work out the size of its output.

**Encrypt `Hello World`** (11 bytes). PKCS7 padding adds $$n$$ bytes, each with the value $$n$$:

$$
n = 16 - (11 \bmod 16) = 5
$$

{% hint style="info" %}
**ⓘ It reads:** “n is equal to 16 minus the quantity 11 modulo 16, which is 5.”
{% endhint %}

| Part | Bytes |
| --- | --- |
| IV | 16 |
| Message | 11 |
| Padding | 5 |
| **Total** | **32** |

In base64, 32 bytes become 44 characters.
