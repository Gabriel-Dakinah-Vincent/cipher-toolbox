---
description: "Every maths idea behind the ciphers, explained with examples."
icon: square-root-variable
---

# The maths behind ciphers

Many ciphers are mathematical functions. Once you can read a function, you can read the formula on a cipher page and work it out by hand.

## Which ideas each cipher uses

| Cipher | Maths ideas |
| --- | --- |
| [Caesar](../ciphers/classical/substitution/caesar-cipher.md) | Functions, modular arithmetic, inverses |
| [Atbash](../ciphers/classical/substitution/atbash-cipher.md) | Functions that are their own inverse |
| [Affine](../ciphers/classical/substitution/affine-cipher.md) | Linear functions, greatest common divisor, modular inverse |
| [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) | Sequences, indices, modular arithmetic |
| [Beaufort](../ciphers/classical/polyalphabetic/beaufort-cipher.md) | Subtraction modulo 26, self-inverse functions |
| [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md) | Sequences defined from earlier terms, piecewise functions |
| [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) | Permutations, periodic functions |
| [Columnar](../ciphers/classical/transposition/columnar-transposition.md) | Permutations, rounding down, grids |
| [XOR](../ciphers/modern/symmetric/xor-cipher.md) | Binary numbers, logic |
| [AES](../ciphers/modern/symmetric/aes-cipher.md) | Blocks, chaining, finite fields |
| [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) | Modular addition, bit rotation, XOR |
| [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) | Prime numbers, modular powers |

## What is a function?

A function is a rule that takes an input and gives back **exactly one** output. Think of a machine: put something in, and one thing comes out. Put the same thing in again, and you get the same result.

It is usually written like this:

$$
y = f(x)
$$

Read it as "y equals f of x".

| Symbol | Name | Meaning |
| --- | --- | --- |
| $$x$$ | input, argument or independent variable | What you put in |
| $$f$$ | the function | The rule |
| $$y$$ | output, value or dependent variable | What comes out. It depends on $$x$$ |

$$f(x)$$ does **not** mean $$f$$ multiplied by $$x$$. It means the result of applying the rule $$f$$ to $$x$$.

The letters are only names. $$f(x) = x + 3$$ and $$g(r) = r + 3$$ describe the same rule.

## How to read a formula

| Written | Read as |
| --- | --- |
| $$y = f(x)$$ | y is equal to f of x |
| $$E(x) = (x + 3) \bmod 26$$ | E of x is equal to x plus 3, modulo 26 |
| $$x_i$$ | x sub i: item number i in a list |
| $$a^{-1}$$ | the inverse of a |
| $$\gcd(a, 26)$$ | the greatest common divisor of a and 26 |
| $$\lfloor x \rfloor$$ | x rounded down |
| $$\min(a, b)$$ | the smaller of a and b |
| $$p \oplus k$$ | p XOR k |
| $$m^e$$ | m to the power e |

## Domain, codomain and range

$$
f: X \to Y
$$

| Term | Meaning | In the Caesar cipher |
| --- | --- | --- |
| Domain $$X$$ | Every allowed input | The numbers 0 to 25 |
| Codomain $$Y$$ | Where outputs may land | The numbers 0 to 25 |
| Range | The outputs you actually get | All of 0 to 25 |

## Letters as numbers

To calculate with letters, give each one its position in the alphabet, starting at 0.

| A | B | C | D | E | F | G | H | I | J | K | L | M |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

| N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |

## Modular arithmetic

$$a \bmod n$$ is the remainder after dividing $$a$$ by $$n$$. With $$n = 26$$, counting past Z starts again at A, like hours on a clock.

```python
def f(x):
    return (x + 3) % 26

print(f(7))  # 10
print(f(25))  # 2
print((-1) % 26)  # 25
```

So H (7) becomes K (10), and Z (25) wraps round to C (2). A negative number wraps the other way: one step before A is Z.

## Inverse functions: how decryption works

Encryption is a function $$E$$. Decryption is its **inverse** $$D$$, the function that undoes it:

$$
D(E(x)) = x
$$

An inverse exists only if no two inputs give the same output. Otherwise there is no way to tell which input you started with.

Multiplying by 2 modulo 26 fails this test, because A (0) and N (13) both become A:

```python
print((2 * 0) % 26)  # 0
print((2 * 13) % 26)  # 0
```

This is why the [Affine cipher](../ciphers/classical/substitution/affine-cipher.md) only accepts some values of `a`.

## Greatest common divisor and coprime numbers

The **greatest common divisor**, $$\gcd(a, b)$$, is the largest whole number that divides both. Two numbers are **coprime** when it is 1.

The [Affine cipher](../ciphers/classical/substitution/affine-cipher.md) needs $$a$$ to be coprime to 26.

```python
from math import gcd

print(gcd(5, 26))  # 1
print(gcd(2, 26))  # 2
```

## Modular inverse

The inverse of $$a$$ modulo $$n$$ is the number $$a^{-1}$$ with:

$$
a \cdot a^{-1} \bmod n = 1
$$

It exists only when $$a$$ and $$n$$ are coprime. It takes the place of division when decrypting.

```python
print(pow(5, -1, 26))  # 21
print((5 * 21) % 26)  # 1
```

## Sequences and indices

A message is a **sequence**: $$x_0, x_1, x_2, \dots$$ The small number is the **index**, and here it starts at 0.

A keyword of length $$n$$ repeats by taking the index modulo $$n$$:

$$
k_i = w_{i \bmod n}
$$

[Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) and [XOR](../ciphers/modern/symmetric/xor-cipher.md) repeat their keys this way. [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md) builds its key stream from earlier letters of the message. It is a **piecewise** function: one rule for the first letters and another for the rest.

## Permutations

A **permutation** rearranges items without changing them. [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) and [Columnar transposition](../ciphers/classical/transposition/columnar-transposition.md) are permutations of the message.

$$n$$ different items can be arranged in $$n!$$ ways, read "n factorial": $$n! = 1 \cdot 2 \cdot 3 \cdots n$$.

```python
from math import factorial

print(factorial(3))  # 6
print(factorial(10))  # 3628800
```

## Counting keys and counting letters

The number of possible keys is the **key space**. The smaller it is, the faster every key can be tried.

| Cipher | Key space |
| --- | --- |
| Caesar | 25 useful shifts |
| Affine | $$12 \cdot 26 = 312$$ |
| Columnar, 10 columns | At most $$10!$$ column orders |
| AES-256 | $$2^{256}$$ |

A large key space is not enough on its own. Substitution ciphers keep letter **frequencies**, so counting letters gives away the message:

```python
from collections import Counter

print(Counter("KHOOR ZRUOG").most_common(1))  # [('O', 3)]
```

## Binary numbers and XOR

Computers store a letter as a **byte**, eight bits. **XOR**, written $$\oplus$$, compares two bits and gives 1 when they differ.

| $$p$$ | $$k$$ | $$p \oplus k$$ |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Applying the same key twice cancels out, which is why one operation both encrypts and decrypts.

```python
p, k = ord("H"), ord("S")
print(format(p, "08b"))  # 01001000
print(format(p ^ k, "08b"))  # 00011011
print(chr((p ^ k) ^ k))  # H
```

## Primes and modular powers

A **prime** number has no divisors except 1 and itself. [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) multiplies two large primes. Multiplying them is quick, but finding them again from the result is believed to be infeasible when they are large enough.

It encrypts with a power taken modulo $$n$$:

$$
c = m^e \bmod n
$$

```python
print(pow(7, 3, 55))  # 13
print(pow(13, 27, 55))  # 7
```

## Finite fields

A **finite field** is a fixed set of values where you can add, subtract, multiply and divide, and always stay inside the set. [AES](../ciphers/modern/symmetric/aes-cipher.md) works in a field of 256 values, one for each possible byte.

Addition in this field is XOR. Multiplying by 2 shifts the bits left, and XORs with `0x11b` if the result no longer fits in a byte.

```python
def double(byte):
    result = byte << 1
    return result ^ 0x11B if result > 0xFF else result

print(hex(double(0x57)))  # 0xae
print(hex(double(0xAE)))  # 0x47
```

## Add, rotate, XOR

[ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) mixes 32-bit numbers with three operations, repeated over 20 rounds:

| Operation | Meaning |
| --- | --- |
| Add | Addition modulo $$2^{32}$$ |
| Rotate | Move bits left. Bits that fall off return on the right |
| XOR | As above |

```python
def rotate(value, places):
    return ((value << places) | (value >> (32 - places))) % 2**32

print((0xFFFFFFFF + 2) % 2**32)  # 1
print(rotate(0x80000000, 1))  # 1
```

## Functions in maths and in code

A Python function may return something different each time you call it. A mathematical function may not. By default, AES, ChaCha20 and RSA add fresh randomness when they encrypt, so the same message and key give different ciphertext. To describe that as a function, the random value has to count as one of the inputs.

## Try it

Work through the [Caesar cipher](../ciphers/classical/substitution/caesar-cipher.md), first by formula and then in code.
