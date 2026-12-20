---
description: "Write the text in a zigzag, then read it row by row."
icon: bars-staggered
---

# Rail Fence cipher


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `rails` | int | `3` | Number of rows, at least 2 |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt railfence "HELLO WORLD" --rails 3
# Encrypted: HOREL OLLWD

cipher-tool decrypt railfence "HOREL OLLWD" --rails 3
# Decrypted: HELLO WORLD
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("railfence", "HELLO WORLD", rails=3)
print(ciphertext)  # HOREL OLLWD

print(decrypt("railfence", ciphertext, rails=3))  # HELLO WORLD
```
{% endtab %}
{% endtabs %}

## How it works

Characters are written diagonally down and up across the rails, then each rail is read from left to right. Letters are only reordered. Spaces count as characters and are kept.

```
H . . . O . . . R . .
. E . L . _ . O . L .
. . L . . . W . . . D
```

## Security

{% hint style="danger" %}
**Not secure.** The number of rails is small, so every option can be tried.
{% endhint %}
