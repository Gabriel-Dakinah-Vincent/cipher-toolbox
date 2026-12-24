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
**ⓘ It reads:** “The row of i is equal to i divided by w, rounded down.”

**ⓘ It reads:** “The column of i is equal to i modulo w.”
{% endhint %}

{% tabs %}
{% tab title="Notation" %}
A *variable* changes from letter to letter. A *constant* stays fixed once you have chosen the key.

| Symbol | Kind | Meaning |
| --- | --- | --- |
| $$i$$ | Variable | Position of the character, starting at 0 |
| $$w$$ | Constant | Width of the grid: the length of the keyword |
| $$n$$ | Variable | Length of the text in characters |
| $$\lfloor \ \rfloor$$ | Constant | Round down to a whole number |

Not sure what a sign means? See the [symbol reference](../../../guides/the-maths-behind-ciphers.md#symbol-reference).
{% endtab %}

{% tab title="Formula" %}
The cipher is a **permutation**: every character is kept and only its place changes.

To decrypt, first find the number of rows from the length $$n$$ of the ciphertext:

$$
r = n / w
$$

{% hint style="info" %}
**ⓘ It reads:** “r is equal to n divided by w.”
{% endhint %}

Then fill the columns in the alphabetical order of the keyword's letters, $$r$$ characters for each, and read the grid row by row. This is the inverse permutation.

More on the ideas used here: [The maths behind ciphers](../../../guides/the-maths-behind-ciphers.md).
{% endtab %}

{% tab title="Statement" %}
Each statement is true or false, and has the form "If ..., then ...".

* **If** two key letters are the same, **then** the one further left comes first. The key `BOOK` reads the columns in the order 1st, 4th, 2nd, 3rd.
* **If** the keyword has $$k$$ different letters, **then** its columns can be ordered in $$k!$$ ways. The key `KEY` has $$3! = 6$$ orders.
* **If** you use the default `pad=True`, **then** spaces are removed and `X` fills the last row. Decryption does not bring the spaces back, and it strips trailing `X`s, including real ones.
* **If** you use `pad=False`, **then** the text comes back exactly, spaces included.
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

**Decrypt `EORXHLODLWLX` with the key `KEY`.** The ciphertext has 12 characters and $$w = 3$$, so $$r = 12 / 3 = 4$$ rows. Each column takes 4 characters, in the key order E, K, Y:

| Order | Column | Takes | Characters |
| --- | --- | --- | --- |
| 1 | E | the first 4 | `EORX` |
| 2 | K | the next 4 | `HLOD` |
| 3 | Y | the last 4 | `LWLX` |

The grid, with the columns back in key order K, E, Y:

| K | E | Y |
| --- | --- | --- |
| H | E | L |
| L | O | W |
| O | R | L |
| D | X | X |

Reading the rows gives `HELLOWORLDXX`. Stripping the padding gives `HELLOWORLD`. The space was removed when encrypting, so it does not come back. With `pad=False` it would.
{% endtab %}
{% endtabs %}

## Security

{% hint style="danger" %}
**Not secure.** Trying column orders and looking for readable fragments breaks short keys.
{% endhint %}
