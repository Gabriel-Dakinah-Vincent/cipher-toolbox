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

The same operation decrypts, so `encrypt` and `decrypt` give the same result.

## Security

{% hint style="danger" %}
**Not secure.** It has the same repeating-key weakness as Vigenère.
{% endhint %}
