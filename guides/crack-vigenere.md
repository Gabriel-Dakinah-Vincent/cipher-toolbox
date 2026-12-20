---
description: "Find a Vigenère keyword with frequency analysis."
icon: magnifying-glass-chart
---

# Crack a Vigenère cipher

A Vigenère keyword has far too many possibilities to guess. But the keyword **repeats**, and that is enough to break it using only the ciphertext.

The idea: if the key is 5 letters long, every 5th letter was shifted by the same amount. Each of those groups is just a Caesar cipher.

{% stepper %}
{% step %}
### Collect the ciphertext

```python
from collections import Counter
from cipher_tool import decrypt

secret = (
    "Nvkdgzkdocsc ug gsi ehhoc at uthubt elq arlrubt zj m ardwmur. Qsd o "
    "yzrs hvxi bsbapq hefwfsq nmbvrcw fvne vqdylgqr byi xsgeid kvel "
    "mbbelqf, opgmifp xts epwgzg wsayro puyr yszgrywq. Hupr ooepjgz epepsed "
    "rahvnip hulx eczp pqhgpve ocaimf slv ycep srhry xtoa zxtsed mz oaj "
    "pmbtfess. Vq cai pzyzh gsi xsgeidg vy e xcar izchrl ysfdess, gsi "
    "bogeidb bq xts bcmswalp fske wtcjd xtfbfkt hup hugtfmes. N vikkbch "
    "owcsid vvoie hutw nsgeid pl dauhpsmzu opxisry wqjrcex oyalmprew, nig "
    "elq oyalmprew dscpef, oao atogpzqf eptqogd gmb op jaiao fk gbxiabr hla "
    "wf aefwryx mbq hmxzvyk fc pzyzh."
)

letters = [c.upper() for c in secret if c.isascii() and c.isalpha()]
```
{% endstep %}

{% step %}
### Find the key length

The **index of coincidence** measures how uneven letter frequencies are. English is uneven (about 0.066), random text is flat (about 0.038). At the right key length, each group looks like English.

```python
def coincidence(group):
    counts = Counter(group)
    total = len(group)
    return sum(n * (n - 1) for n in counts.values()) / (total * (total - 1))

def average(length):
    return sum(coincidence(letters[i::length]) for i in range(length)) / length

# The first length that looks like English (multiples of it will too)
key_length = next(n for n in range(1, 13) if average(n) > 0.06)
print(key_length)  # 5
```
{% endstep %}

{% step %}
### Solve each position

Try all 26 shifts on every group and keep the one whose letter counts are closest to English (a **chi-squared** test).

```python
ENGLISH = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4,
           6.7, 7.5, 1.9, 0.095, 6.0, 6.3, 9.1, 2.8, 0.98, 2.4, 0.15, 2.0, 0.074]

def distance(group, shift):
    counts = Counter((ord(c) - 65 - shift) % 26 for c in group)
    expected = [len(group) * f / 100 for f in ENGLISH]
    return sum((counts[i] - e) ** 2 / e for i, e in enumerate(expected))

def best_letter(group):
    return chr(65 + min(range(26), key=lambda shift: distance(group, shift)))

key = "".join(best_letter(letters[i::key_length]) for i in range(key_length))
print(key)  # LEMON
```
{% endstep %}

{% step %}
### Read the message

```python
message = decrypt("vigenere", secret, key=key)
print(message[:58])  # Cryptography is the study of hiding the meaning of a messa
```
{% endstep %}
{% endstepper %}

## When does this work?

It needs enough text. With several hundred letters and a short key it is reliable. A very short message, or a key as long as the message, leaves no repetition to measure.

{% hint style="info" %}
A key that is random, as long as the message and never reused is called a one-time pad, and it cannot be broken this way.
{% endhint %}
