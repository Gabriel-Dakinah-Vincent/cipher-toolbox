---
description: "Write the text in rows, then read the columns in keyword order."
icon: table-columns
---

# Columnar transposition


## Parameters

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | str | `"KEY"` | Its alphabetical order sets the column order |
| `pad` | bool | `True` | New in 0.1.10. `False` keeps spaces and adds no padding |

## Example

{% tabs %}
{% tab title="CLI" %}
```bash
cipher-tool encrypt columnar "HELLO WORLD" --key "KEY"
# Encrypted: EORXHLODLWLX

cipher-tool decrypt columnar "EORXHLODLWLX" --key "KEY"
# Decrypted: HELLOWORLD
```
{% endtab %}

{% tab title="Python" %}
```python
from cipher_tool import encrypt, decrypt

ciphertext = encrypt("columnar", "HELLO WORLD", key="KEY")
print(ciphertext)  # EORXHLODLWLX

print(decrypt("columnar", ciphertext, key="KEY"))  # HELLOWORLD
```
{% endtab %}
{% endtabs %}

## Exact mode

{% hint style="info" %}
**New in 0.1.10**, which is not yet on PyPI. See [how to get it](../../../getting-started/installation.md#features-not-yet-on-pypi).
{% endhint %}

{% code title="Keep the text exactly (0.1.10)" %}
```bash
cipher-tool encrypt columnar "HELLO WORLD" --key "KEY" --no-pad
# Encrypted: EOODHLWLL R

cipher-tool decrypt columnar "EOODHLWLL R" --key "KEY" --no-pad
# Decrypted: HELLO WORLD
```
{% endcode %}

## How it works

The text is laid out in rows as wide as the keyword. Columns are read in the alphabetical order of the keyword's letters.

By default, spaces are removed and the last row is padded with `X`. Decryption strips trailing `X`s, **including real ones**.

$$
row(i) = \lfloor i / w \rfloor \qquad column(i) = i \bmod w
$$

{% hint style="info" %}
**It reads:** “The row of i is equal to i divided by w, rounded down.”

**It reads:** “The column of i is equal to i modulo w.”
{% endhint %}

{% tabs %}
{% tab title="Formula" %}
| Symbol | Meaning |
| --- | --- |
| $$i$$ | Position of the character, starting at 0 |
| $$w$$ | Width of the grid: the length of the keyword |
| $$\lfloor \ \rfloor$$ | Round down to a whole number |

The cipher is a **permutation**: every character is kept and only its place changes.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Solution" %}
**Encrypt `HELLO WORLD` with the key `KEY`**, so $$w = 3$$. Spaces are removed and two `X`s fill the last row.

| K | E | Y |
| --- | --- | --- |
| H | E | L |
| L | O | W |
| O | R | L |
| D | X | X |

For example, position 7 is in row $$\lfloor 7 / 3 \rfloor = 2$$ and column $$7 \bmod 3 = 1$$, which holds R.

Read the columns in the alphabetical order of the key letters:

| Order | Column | Characters |
| --- | --- | --- |
| 1 | E | `EORX` |
| 2 | K | `HLOD` |
| 3 | Y | `LWLX` |

The result is `EORXHLODLWLX`.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** Trying column orders and looking for readable fragments breaks short keys.
{% endhint %}
