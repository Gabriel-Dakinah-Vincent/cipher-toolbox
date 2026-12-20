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

$$
P = 2(rails - 1) \qquad t = i \bmod P \qquad rail(i) = \min(t,\ P - t)
$$

{% hint style="info" %}
**It reads:** “P is equal to two times rails minus one.”

**It reads:** “t is equal to i modulo P.”

**It reads:** “The rail of i is equal to the smaller of t and P minus t.”
{% endhint %}

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$i$$ | Position of the character, starting at 0 |
| $$P$$ | Period: how many steps one full zigzag takes |
| $$t$$ | Where position $$i$$ falls inside the zigzag |
| $$rail(i)$$ | The row the character goes on, starting at 0 |

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO WORLD` with 3 rails**, so $$P = 4$$.

| $$i$$ | Character | $$t = i \bmod 4$$ | Rail |
| --- | --- | --- | --- |
| 0 | H | 0 | 0 |
| 1 | E | 1 | 1 |
| 2 | L | 2 | 2 |
| 3 | L | 3 | 1 |
| 4 | O | 0 | 0 |
| 5 | space | 1 | 1 |
| 6 | W | 2 | 2 |
| 7 | O | 3 | 1 |
| 8 | R | 0 | 0 |
| 9 | L | 1 | 1 |
| 10 | D | 2 | 2 |

Read each rail from left to right:

| Rail | Characters |
| --- | --- |
| 0 | `HOR` |
| 1 | `EL OL` |
| 2 | `LWD` |

Joined together, the result is `HOREL OLLWD`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The number of rails is small, so every option can be tried.
{% endhint %}
