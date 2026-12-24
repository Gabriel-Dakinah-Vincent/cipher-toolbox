---
description: "Public-key encryption with RSA-OAEP and SHA-256."
icon: user-lock
---

# RSA

{% hint style="warning" %}
Without a key file, the key pair lasts only as long as the Python process. The CLI **cannot decrypt** what an earlier run encrypted.
{% endhint %}

## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key_size` | int | `2048` | Bits, at least 1024. Use 2048 or more |
| `private_key_file` | str | none | New in 0.1.10. Encrypts and decrypts |
| `public_key_file` | str | none | New in 0.1.10. Encrypts only |
| `passphrase` | str | none | New in 0.1.10. Unlocks a protected private key |

## Example

Within one Python process:

```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("rsa", "HELLO")
print(decrypt("rsa", ciphertext))  # HELLO
```

## Key files

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../../../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

{% stepper %}
{% step %}
### Create a key pair

{% code title="0.1.10" %}
```bash
cipher-tool keygen rsa_key.pem
```
{% endcode %}

This writes `rsa_key.pem` (private) and `rsa_key.pem.pub` (public). Existing files are never overwritten.
{% endstep %}

{% step %}
### Encrypt with the public key

{% code title="0.1.10" %}
```bash
cipher-tool encrypt rsa "HELLO" --public-key rsa_key.pem.pub
```
{% endcode %}
{% endstep %}

{% step %}
### Decrypt with the private key

{% code title="0.1.10" %}
```bash
cipher-tool decrypt rsa "<ciphertext>" --private-key rsa_key.pem
```
{% endcode %}
{% endstep %}
{% endstepper %}

Add `--passphrase` to `keygen` to protect the private key. You are prompted for the passphrase, or it is read from `CIPHER_TOOL_PASSPHRASE`.

{% hint style="danger" %}
Keep the private key secret and never commit it to version control. It is created readable only by you, except on Windows, where this is not enforced.
{% endhint %}

## How it works

Text is encrypted with RSA-OAEP. Long messages are split into blocks, and the output is base64 of a block count followed by the blocks.

$$
c = m^e \bmod n \qquad m = c^d \bmod n
$$

{% hint style="info" %}
**ⓘ It reads:** “c is equal to m to the power e, modulo n.”

**ⓘ It reads:** “m is equal to c to the power d, modulo n.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$m$$, $$c$$ | Variable | Message and ciphertext, as numbers |
| $$p$$, $$q$$ | Constant | Two secret prime numbers |
| $$n = pq$$ | Constant | Part of both keys |
| $$\varphi(n) = (p - 1)(q - 1)$$ | Constant | Used to make the keys |
| $$e$$ | Constant | Public exponent. This library uses 65537 |
| $$d$$ | Constant | Private exponent, with $$e \cdot d \bmod \varphi(n) = 1$$ |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
Encrypting is a **power function** of the message: the message $$m$$ is the base and the exponent $$e$$ is fixed. An exponential function is the other way round, with a fixed base and a changing exponent.

Decryption works because the two exponents undo each other:

$$
e \cdot d \bmod \varphi(n) = 1 \quad \Rightarrow \quad (m^e)^d \bmod n = m
$$

{% hint style="info" %}
**ⓘ It reads:** “If e times d, modulo phi of n, is equal to 1, then m to the power e, to the power d, modulo n, is equal to m.”
{% endhint %}

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** $$e \cdot d \bmod \varphi(n) = 1$$, **then** decrypting with $$d$$ returns the message: $$D(E(m)) = m$$.
* **If** you encrypt the same message twice, **then** the two ciphertexts differ, because OAEP padding adds a random value. Both decrypt to the original.
* **If** an attacker can factor $$n$$ into $$p$$ and $$q$$, **then** they can work out $$\varphi(n)$$ and $$d$$. Factoring a large $$n$$ is believed to be hard, but nobody has proved it.
* **If** a message is longer than 190 bytes with a 2048-bit key, **then** it is split into blocks.
{% endtab %}

{% tab title="Solution" %}
{% hint style="warning" %}
This is **textbook RSA with tiny numbers**, to show the idea. It is not secure. The library uses large primes and OAEP padding.
{% endhint %}

| Step | Calculation |
| --- | --- |
| Choose primes | $$p = 5$$, $$q = 11$$ |
| Multiply | $$n = 5 \cdot 11 = 55$$ |
| Count | $$\varphi(n) = 4 \cdot 10 = 40$$ |
| Public exponent | $$e = 3$$ |
| Private exponent | $$d = 27$$, because $$3 \cdot 27 = 81$$ and $$81 \bmod 40 = 1$$ |
| Encrypt $$m = 7$$ | $$7^3 = 343$$ and $$343 \bmod 55 = 13$$ |
| Decrypt $$c = 13$$ | $$13^{27} \bmod 55 = 7$$ |

**How to compute $$13^{27} \bmod 55$$ by hand.** Square again and again, keeping only the remainder modulo 55:

| Power | Calculation | Remainder |
| --- | --- | --- |
| $$13^1$$ | | 13 |
| $$13^2$$ | $$13 \cdot 13 = 169$$ | 4 |
| $$13^4$$ | $$4 \cdot 4 = 16$$ | 16 |
| $$13^8$$ | $$16 \cdot 16 = 256$$ | 36 |
| $$13^{16}$$ | $$36 \cdot 36 = 1296$$ | 31 |

Because $$27 = 16 + 8 + 2 + 1$$, multiply the matching remainders, again keeping the remainder modulo 55:

| Step | Calculation | Remainder |
| --- | --- | --- |
| $$13^{16} \cdot 13^8$$ | $$31 \cdot 36 = 1116$$ | 16 |
| $$\cdot \ 13^2$$ | $$16 \cdot 4 = 64$$ | 9 |
| $$\cdot \ 13^1$$ | $$9 \cdot 13 = 117$$ | 7 |

The result is 7, the message you started with.

**In this library:** a 2048-bit key holds $$256 - 2 \cdot 32 - 2 = 190$$ bytes per block, so a 200-byte message needs 2 blocks.
{% endtab %}
{% endtabs %}
