---
description: "Recover a Caesar message without knowing the shift."
icon: unlock
---

# Break a Caesar cipher

You intercepted this message and do not know the shift:

```
AOL XBPJR IYVDU MVE QBTWZ VCLY AOL SHGF KVN
```

A Caesar cipher has only 25 useful shifts, so you can simply try all of them. This is called a **brute-force attack**.

{% stepper %}
{% step %}
### Try every shift

```python
from cipher_tool import decrypt

secret = "AOL XBPJR IYVDU MVE QBTWZ VCLY AOL SHGF KVN"

candidates = {shift: decrypt("caesar", secret, shift=shift) for shift in range(1, 26)}
for shift, text in candidates.items():
    print(shift, text)
```

Reading down the list, only one line is English.
{% endstep %}

{% step %}
### Let the computer pick

Count common English words in each candidate and keep the best.

```python
common = {"THE", "AND", "OF", "TO", "IN", "IS", "OVER", "THAT"}

def score(text):
    return sum(word in common for word in text.split())

best = max(candidates, key=lambda shift: score(candidates[shift]))
print(best)  # 7
print(candidates[best])  # THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG
```
{% endstep %}
{% endstepper %}

## What this teaches

A cipher is only as strong as the number of keys an attacker has to try. 25 is far too few. Modern ciphers have around 2^256 keys, which cannot be searched.

Next: [crack a Vigenère cipher](crack-vigenere.md), where brute force is no longer enough.
