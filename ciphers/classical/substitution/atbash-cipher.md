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

## Security

{% hint style="danger" %}
**Not secure.** The mapping is fixed and public. Anyone who recognises it can read the message.
{% endhint %}
