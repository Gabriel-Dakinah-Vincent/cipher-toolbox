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
**ⓘ It reads:** “P is equal to two times rails minus one.”

**ⓘ It reads:** “t is equal to i modulo P.”

**ⓘ It reads:** “The rail of i is equal to the smaller of t and P minus t.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$i$$ | Variable | Position of the character, starting at 0 |
| $$rails$$ | Constant | Number of rails. It must be at least 2 |
| $$P$$ | Constant | Period: how many steps one full zigzag takes |
| $$t$$ | Variable | Where position $$i$$ falls inside the zigzag |
| $$rail(i)$$ | Function | The row the character goes on, starting at 0 |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
The cipher is a **permutation**: every character is kept and only its place changes. Encrypting reads the characters rail by rail instead of position by position.

To decrypt, use the same formula to find which rail each position belongs to. Then:

1. Count how many positions fall on each rail.
2. Cut the ciphertext into pieces of those sizes, one piece per rail.
3. Put each piece back into its positions, in order. This is the inverse permutation.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** $$rails < 2$$, **then** the library raises `ValueError`, because there is no zigzag.
* **If** a text has $$n$$ characters, **then** every position is used exactly once, so the cipher only rearranges the characters and decrypting restores them.
* **If** you know the number of rails, **then** you can rebuild the zigzag and decrypt. The number of rails is the whole key.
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

**Decrypt `HOREL OLLWD` with 3 rails.** The rail formula puts positions 0, 4 and 8 on rail 0, positions 1, 3, 5, 7 and 9 on rail 1, and positions 2, 6 and 10 on rail 2. So the ciphertext is cut into pieces of 3, 5 and 3 characters:

| Rail | Positions | Piece of the ciphertext |
| --- | --- | --- |
| 0 | 0, 4, 8 | `HOR` |
| 1 | 1, 3, 5, 7, 9 | `EL OL` |
| 2 | 2, 6, 10 | `LWD` |

Put each character back at its position:

| Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Character | H | E | L | L | O | space | W | O | R | L | D |

Reading the positions in order gives `HELLO WORLD`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** The number of rails is small, so every option can be tried.
{% endhint %}
