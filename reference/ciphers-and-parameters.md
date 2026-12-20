---
description: Supported ciphers, parameters, and format conventions.
---

# Ciphers and parameters

### Supported ciphers

#### Classical

* Substitution: Caesar, Atbash, Affine
* Polyalphabetic: Vigenère, Autokey, Beaufort
* Transposition: Rail Fence, Columnar

#### Modern

* Symmetric: XOR, AES, ChaCha20
* Asymmetric: RSA

### Parameters

| Cipher    | Parameters | Type | Notes             | Example          |
| --------- | ---------- | ---- | ----------------- | ---------------- |
| caesar    | `shift`    | int  | 0–25              | `shift=3`        |
| atbash    | None       | -    | -                 | -                |
| affine    | `a`, `b`   | int  | `a` coprime to 26 | `a=5, b=8`       |
| vigenere  | `key`      | str  | non-empty         | `key="SECRET"`   |
| autokey   | `key`      | str  | non-empty         | `key="KEY"`      |
| beaufort  | `key`      | str  | non-empty         | `key="KEY"`      |
| railfence | `rails`    | int  | >= 2              | `rails=3`        |
| columnar  | `key`      | str  | non-empty         | `key="KEY"`      |
| xor       | `key`      | str  | non-empty         | `key="SECRET"`   |
| aes       | `key`      | str  | password string   | `key="password"` |
| chacha20  | `key`      | str  | password string   | `key="password"` |
| rsa       | `key_size` | int  | default 2048, minimum 1024 | `key_size=2048`  |

#### Added in 0.1.10

{% hint style="info" %}
Items marked **0.1.10** are on the `main` branch but not yet on PyPI. To use them now, install from source: `pip install "git+https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox.git"`
{% endhint %}

| Cipher        | Parameter                             | Default | Notes                                   |
| ------------- | ------------------------------------- | ------- | --------------------------------------- |
| aes, chacha20 | `authenticated`                       | `False` | Tamper detection; requires `key`        |
| columnar      | `pad`                                 | `True`  | `False` round-trips the text exactly    |
| rsa           | `private_key_file`, `public_key_file` | none    | Give one; public keys can only encrypt  |
| rsa           | `passphrase`                          | none    | For a protected private key             |

### Input / output conventions

{% hint style="info" %}
Cipher Toolbox is educational. Text handling can vary by cipher. Check results with short known test vectors.
{% endhint %}

* Classical ciphers typically operate on letters.
* Columnar removes spaces and pads with `X` unless `pad=False` (0.1.10).
* Since 0.1.10, classical ciphers leave non-ASCII letters unchanged.
* `xor` ciphertext is hex.
* `aes`, `chacha20`, and `rsa` ciphertext is base64.
* AES/ChaCha20/RSA ciphertext varies per run.

### Security

{% hint style="warning" %}
Do not use this package to secure sensitive data. Use production-grade libraries instead.

Without `key`, `aes` and `chacha20` use a public built-in key, which gives no secrecy.
{% endhint %}
