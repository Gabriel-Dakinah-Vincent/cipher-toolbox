---
description: "Use encrypt() and decrypt() from your own code."
icon: code
---

# Python API

## encrypt and decrypt

{% code title="Signatures" %}
```python
# encrypt(cipher_name, text, **params) -> str
# decrypt(cipher_name, text, **params) -> str
```
{% endcode %}

`cipher_name` is not case sensitive. `params` are listed in [Ciphers and parameters](ciphers-and-parameters.md).

{% code title="Basic usage" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("vigenere", "HELLO WORLD", key="SECRET")
print(ciphertext)  # ZINCS PGVNU

print(decrypt("vigenere", ciphertext, key="SECRET"))  # HELLO WORLD
```
{% endcode %}

## Handle errors

| Exception | When |
| --- | --- |
| `ValueError` | Unknown cipher, invalid key or parameter value, or failed decryption |
| `TypeError` | A parameter the cipher does not take |

```python
from cipher_tool import encrypt

try:
    encrypt("affine", "test", a=2, b=3)
except ValueError as error:
    print(error)  # 'a' must be coprime to 26
```

## Process several messages

```python
from cipher_tool import encrypt, decrypt

messages = ["HELLO", "WORLD"]
encrypted = [encrypt("vigenere", message, key="SECRET") for message in messages]
print(encrypted)  # ['ZINCS', 'OSTCH']
print([decrypt("vigenere", item, key="SECRET") for item in encrypted])  # ['HELLO', 'WORLD']
```

## Added in 0.1.10

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

{% code title="0.1.10" %}
```python
from cipher_tool import encrypt, decrypt
from cipher_tool.core.registry import describe_ciphers
from cipher_tool.modern.asymmetric.rsa.model import RSACipher

# Names, families and parameters, read from the code
print(describe_ciphers()[0]["name"])  # caesar

# An RSA key pair on disk
RSACipher.generate_key_files("python_key.pem")
ciphertext = encrypt("rsa", "HELLO", public_key_file="python_key.pem.pub")
print(decrypt("rsa", ciphertext, private_key_file="python_key.pem"))  # HELLO
```
{% endcode %}

`generate_key_files` and `RSACipher` accept a `passphrase`.
