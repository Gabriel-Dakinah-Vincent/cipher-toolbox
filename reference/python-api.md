---
description: Programmatic usage via encrypt() and decrypt().
---

# Python API

### Install

{% code title="Install (Python)" %}
```bash
pip install cipher-toolbox
```
{% endcode %}

### Basic usage

{% code title="Basic usage" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("caesar", "HELLO WORLD", shift=3)
plaintext = decrypt("caesar", ciphertext, shift=3)

print(ciphertext)  # KHOOR ZRUOG
print(plaintext)   # HELLO WORLD
```
{% endcode %}

### Input and output formats

* Classical ciphers usually return text.
* `xor` returns **hex**.
* `aes`, `chacha20`, and `rsa` return **base64**.
* For `aes`, `chacha20`, and `rsa`, ciphertext can vary per run.
  * This is expected due to random nonces, IVs, and padding.

{% hint style="info" %}
Items marked **0.1.10** are on the `main` branch but not yet on PyPI. To use them now, install from source: `pip install "git+https://github.com/Gabriel-Dakinah-Vincent/cipher-toolbox.git"`
{% endhint %}

### Options added in 0.1.10

{% code title="Authenticated mode, exact columnar, RSA key files (0.1.10)" %}
```python
from cipher_tool import encrypt, decrypt
from cipher_tool.modern.asymmetric.rsa.model import RSACipher

# AES or ChaCha20: detects tampering, needs a key
token = encrypt("aes", "secret", key="a long passphrase", authenticated=True)
print(decrypt("aes", token, key="a long passphrase", authenticated=True))

# Columnar: keep spaces and add no padding
ciphertext = encrypt("columnar", "HELLO WORLD", key="KEY", pad=False)
print(decrypt("columnar", ciphertext, key="KEY", pad=False))

# RSA: create a key pair once (existing files are never overwritten)
RSACipher.generate_key_files("python_key.pem")
ciphertext = encrypt("rsa", "HELLO", public_key_file="python_key.pem.pub")
print(decrypt("rsa", ciphertext, private_key_file="python_key.pem"))
```
{% endcode %}

`RSACipher` and `generate_key_files` also accept a `passphrase`.

### Error handling

{% code title="Error handling" %}
```python
from cipher_tool import encrypt

try:
    encrypt("invalid_cipher", "test")
except ValueError as e:
    print(e)
```
{% endcode %}

<details>

<summary>More examples</summary>

#### Classical

{% code title="Classical ciphers" %}
```python
from cipher_tool import encrypt, decrypt

print(encrypt("atbash", "HELLO"))
print(encrypt("affine", "HELLO", a=5, b=8))
print(encrypt("vigenere", "HELLO WORLD", key="SECRET"))
print(encrypt("railfence", "HELLO WORLD", rails=3))
```
{% endcode %}

#### Modern

{% code title="Modern primitives" %}
```python
from cipher_tool import encrypt

print(encrypt("xor", "HELLO", key="SECRET"))
print(encrypt("aes", "Hello World", key="mypassword"))  # varies per run
print(encrypt("chacha20", "Hello World", key="mypassword"))  # varies per run
print(encrypt("rsa", "HELLO", key_size=2048))  # varies per run
```
{% endcode %}

#### Batch processing

{% code title="Batch processing" %}
```python
from cipher_tool import encrypt, decrypt

messages = ["HELLO", "WORLD", "CIPHER", "TOOLBOX"]
key = "SECRET"

encrypted = [encrypt("vigenere", msg, key=key) for msg in messages]
decrypted = [decrypt("vigenere", msg, key=key) for msg in encrypted]

print(encrypted)
print(decrypted)
```
{% endcode %}

</details>
