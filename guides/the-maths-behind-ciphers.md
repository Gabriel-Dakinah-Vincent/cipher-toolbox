---
description: "Every maths idea behind the ciphers, explained with examples."
icon: square-root-variable
---

# The maths behind ciphers

Many ciphers are mathematical functions. Once you can read a function, you can read the formula on a cipher page and work it out by hand.

One introductory maths course defines mathematics as “the study of patterns and structures”, a definition it credits to the American Mathematical Society. That fits ciphers well. A cipher is a pattern (the same rule applied to every letter) with a structure (a rule that can be undone). This page covers only the ideas used in this project, each shown on a real cipher.

## Which ideas each cipher uses

| Cipher | Maths ideas |
| --- | --- |
| [Caesar](../ciphers/classical/substitution/caesar-cipher.md) | Sets, functions, bijections, modular arithmetic, inverses |
| [Atbash](../ciphers/classical/substitution/atbash-cipher.md) | Functions that are their own inverse, linear functions |
| [Affine](../ciphers/classical/substitution/affine-cipher.md) | Linear functions and equations, greatest common divisor, modular inverse, counting, inclusion–exclusion, pigeonhole principle |
| [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) | Sequences, indices, modular arithmetic, the rule of product |
| [Beaufort](../ciphers/classical/polyalphabetic/beaufort-cipher.md) | Subtraction modulo 26, self-inverse functions |
| [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md) | Sequences defined from earlier terms, piecewise functions |
| [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) | Permutations, periodic functions |
| [Columnar](../ciphers/classical/transposition/columnar-transposition.md) | Permutations, factorials, rounding down, grids |
| [XOR](../ciphers/modern/symmetric/xor-cipher.md) | Binary numbers, Boolean logic, the laws of XOR |
| [AES](../ciphers/modern/symmetric/aes-cipher.md) | Blocks, chaining, finite fields, powers of 2 |
| [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) | Modular addition, bit rotation, XOR |
| [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) | Prime numbers, power functions, modular powers |

## Sets: the alphabet and the keys

A **set** is a collection of different items, written in curly brackets. The alphabet is a set:

$$
A = \{A, B, C, \dots, Z\}
$$

Read it as "A is the set containing A, B, C, and so on up to Z".

| Written | Read as |
| --- | --- |
| $$x \in A$$ | x is an element of A: x is one of the letters |
| $$|A| = 26$$ | the size of A is 26 |
| $$\forall x \in A$$ | for every x in A |
| $$\{a \mid 1 \le a \le 25\}$$ | the set of all a such that a is between 1 and 25 |
| $$\mathbb{Z}$$ | the integers: whole numbers, including negative ones |
| $$\mathbb{N}$$ | the natural numbers: 0, 1, 2, and so on |

The last form is called **set-builder notation**. It describes a set by a rule instead of listing it. The values of $$a$$ that the [Affine cipher](../ciphers/classical/substitution/affine-cipher.md) accepts form a set:

$$
\{a \mid 1 \le a \le 25 \text{ and } \gcd(a, 26) = 1\}
$$

```python
from math import gcd

alphabet = [chr(n) for n in range(ord("A"), ord("Z") + 1)]
print(len(alphabet))  # 26
print(sorted({a for a in range(1, 26) if gcd(a, 26) == 1}))  # [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
```

The Caesar cipher takes its shift from $$\mathbb{Z}$$, so a shift can be negative or larger than 25. The cipher reduces it modulo 26.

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

A function can also be written as a list of **ordered pairs**, input first. Caesar with a shift of 3 starts $$(0, 3), (1, 4), (2, 5), \dots$$ and no input appears in two pairs.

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
| $$x \in A$$ | x is an element of A |
| $$|A|$$ | the size of the set A |
| $$n!$$ | n factorial |
| $$P \Rightarrow Q$$ | if P, then Q |
| $$P \Leftrightarrow Q$$ | P if and only if Q |
| $$\neg P$$ | not P |
| $$P \land Q$$ | P and Q |
| $$P \lor Q$$ | P or Q |

## Notation, formulas and statements

Each cipher page has a **How it works** section with tabs. They separate the three things a piece of maths is made of.

| Tab | What it holds | Example |
| --- | --- | --- |
| Notation | What each symbol means | $$x$$ is a letter's number, $$shift$$ is fixed |
| Formula | The rule, written as a function | $$E(x) = (x + shift) \bmod 26$$ |
| Statement | A claim that is true or false | If you decrypt with the same shift, you get the original letter back |
| Solution | The rule worked out by hand, encrypting and then decrypting | `HELLO` becomes `KHOOR` and returns to `HELLO` |

**Notation.** Every symbol is one of these kinds:

| Kind | Meaning | In Caesar |
| --- | --- | --- |
| Variable | Changes from input to input | $$x$$, the letter |
| Constant | Fixed once the key is chosen | $$shift$$ and 26 |
| Coefficient | A constant that multiplies a variable | $$a$$ in the Affine cipher |
| Function | A rule that gives an output | $$E$$ and $$D$$ |
| Operator | Combines two values | $$+$$, $$\bmod$$, $$\oplus$$ |

**Statements** are written "If P, then Q". The arrow $$P \Rightarrow Q$$ means the same. A statement can be tested, and each one on the cipher pages follows from the formula or can be tried in code. $$P \Leftrightarrow Q$$ means both $$P \Rightarrow Q$$ and $$Q \Rightarrow P$$.

Take care with the reverse direction. "If the shift is 29, then it acts like a shift of 3" is true. "If it acts like a shift of 3, then the shift is 29" is false, because the shift could be 3, or 29, or $$-23$$.

Some cipher pages do not have a Solution tab. [AES](../ciphers/modern/symmetric/aes-cipher.md) and [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) take many rounds of mixing, which is not practical to work by hand. They show the size of the output instead.

The formulas are written in a notation called LaTeX. For example, `\bmod` gives $$\bmod$$, `\oplus` gives $$\oplus$$ and `x_i` gives $$x_i$$. You never need to type it to use the library.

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

Starting at 0 matters. Z is 25, and the next number, 26, becomes 0 modulo 26, which is A. If A were 1, Z would be 26 and $$26 \bmod 26 = 0$$ would be no letter at all.

```python
print(ord("H") - ord("A"))  # 7
print(chr(7 + ord("A")))  # H
```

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

The remainder is always between 0 and $$n - 1$$, so $$a \bmod 26$$ is a function whose outputs are bounded: it takes every whole number and gives back one of 0 to 25. This is what keeps a cipher's output inside the alphabet.

Written without $$\bmod$$, the Caesar cipher with a shift of 3 is a **piecewise function**, with one rule for letters before X and another for the last three:

$$
E(x) = \begin{cases} x + 3 & 0 \le x \le 22 \\ x - 23 & 23 \le x \le 25 \end{cases}
$$

Read it as "E of x is x plus 3 when x is between 0 and 22, and x minus 23 when x is between 23 and 25". Both pieces give the same result as $$(x + 3) \bmod 26$$.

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

Three words describe how a function treats its inputs and outputs:

| Word | Meaning | Test |
| --- | --- | --- |
| Injective (one-to-one) | Different inputs always give different outputs | No two letters share a ciphertext letter |
| Surjective (onto) | Every value of the codomain is an output | Every letter can appear in the ciphertext |
| Bijective | Both of the above | The function can be undone |

A function has an inverse exactly when it is a **bijection**. Every substitution cipher must be one, or decryption would be ambiguous. On a finite set such as the alphabet, a function from the set to itself that is one-to-one is automatically onto, so checking one property is enough.

[Atbash](../ciphers/classical/substitution/atbash-cipher.md) and [Beaufort](../ciphers/classical/polyalphabetic/beaufort-cipher.md) go further. They are their own inverse: $$E(E(x)) = x$$. Encrypting and decrypting are the same operation.

## Linear functions

A **linear function** has the form:

$$
f(x) = a x + b
$$

Read it as "f of x is a times x plus b". The coefficient $$a$$ is the **slope** and the constant $$b$$ is the **offset**. The three substitution ciphers are all linear functions followed by $$\bmod 26$$:

| Cipher | $$a$$ | $$b$$ | Rule |
| --- | --- | --- | --- |
| [Caesar](../ciphers/classical/substitution/caesar-cipher.md) | 1 | the shift | $$x + shift$$ |
| [Atbash](../ciphers/classical/substitution/atbash-cipher.md) | $$-1$$ | 25 | $$25 - x$$ |
| [Affine](../ciphers/classical/substitution/affine-cipher.md) | any $$a$$ coprime to 26 | any | $$a x + b$$ |

```python
def f(x, a, b):
    return (a * x + b) % 26

print(f(7, 1, 3))  # 10
print(f(7, -1, 25))  # 18
print(f(7, 5, 8))  # 17
```

The three results are 10 (K), 18 (S) and 17 (R). H (7) becomes K with Caesar, S with Atbash and R with Affine.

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

## Solving a linear equation

Decrypting an Affine letter means solving an equation for $$x$$. Ordinary equations are solved by keeping the two sides balanced: do the same thing to both sides until $$x$$ stands alone.

$$
3x + 2 = 11 \;\Rightarrow\; 3x = 9 \;\Rightarrow\; x = 3
$$

The last step divides both sides by 3. Modulo 26 there is no division, so you multiply by the modular inverse instead. To decrypt R (17) with $$a = 5$$ and $$b = 8$$:

$$
5x + 8 = 17 \;\Rightarrow\; 5x = 9 \;\Rightarrow\; x = 21 \cdot 9 \bmod 26 = 7
$$

and 7 is H. This is the step the [Affine cipher](../ciphers/classical/substitution/affine-cipher.md) page works through for every letter.

```python
print((21 * (17 - 8)) % 26)  # 7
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

### The rule of product

If one choice can be made in $$m$$ ways and, independently, a second in $$n$$ ways, there are $$m \cdot n$$ ways to make both. Every pair of choices is one element of the **Cartesian product** of the two sets.

* [Affine](../ciphers/classical/substitution/affine-cipher.md): 12 choices of $$a$$ and 26 of $$b$$ give $$12 \cdot 26 = 312$$ keys.
* [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md): each of the $$k$$ letters of the keyword has 26 choices, so there are $$26^k$$ keywords. This is the number of **arrangements with repetition**.

If the letters must all be different, as is usual for a [Columnar](../ciphers/classical/transposition/columnar-transposition.md) keyword, each choice leaves one fewer. A keyword of 6 different letters can be chosen in $$26 \cdot 25 \cdot 24 \cdot 23 \cdot 22 \cdot 21$$ ways. This is written $$P(26, 6) = \dfrac{26!}{20!}$$.

The order of the letters matters, so a keyword is counted as an arrangement and not as a combination.

```python
from math import perm

print(26 ** 3)  # 17576
print(26 ** 6)  # 308915776
print(perm(26, 6))  # 165765600
print(12 * 26)  # 312
```

### The rule of sum and the difference rule

If a choice can be made in one of two ways that cannot both happen, add the counts. To count the items that are **not** something, subtract the ones that are: $$|\text{everything}| - |\text{those that are}|$$.

### Inclusion–exclusion

How many values of $$a$$ share a factor with 26? The only prime factors of 26 are 2 and 13. Among the numbers 1 to 26, there are 13 multiples of 2 and 2 multiples of 13. The number 26 is in both lists, so adding them counts it twice. Take it off once:

$$
|S_2 \cup S_{13}| = |S_2| + |S_{13}| - |S_2 \cap S_{13}| = 13 + 2 - 1 = 14
$$

Read it as "the size of the union is the size of the first set plus the size of the second, minus the size of the overlap". The rest are coprime to 26, by the difference rule: $$26 - 14 = 12$$.

```python
multiples_of_2 = {n for n in range(1, 27) if n % 2 == 0}
multiples_of_13 = {n for n in range(1, 27) if n % 13 == 0}
print(len(multiples_of_2 | multiples_of_13))  # 14
print(26 - len(multiples_of_2 | multiples_of_13))  # 12
```

### The pigeonhole principle

If more than $$n$$ items are put into $$n$$ boxes, some box holds at least two. In the Affine cipher with $$a = 2$$, the 26 letters are sent to only 13 possible outputs, so two letters must share one. That is exactly why decryption is impossible.

```python
outputs = {(2 * x + 8) % 26 for x in range(26)}
print(len(outputs))  # 13
```

The same principle explains why letter frequencies matter. A text of 27 letters has more letters than the alphabet has symbols, so at least one letter appears twice.

## Logic: true, false and statements

Logic works with statements that are either true (1) or false (0). Three connectives combine them:

| Connective | Written | True when |
| --- | --- | --- |
| Not | $$\neg A$$ | $$A$$ is false |
| And | $$A \land B$$ | both are true |
| Or | $$A \lor B$$ | at least one is true |

This page writes "and" as $$\land$$ and "or" as $$\lor$$, and never as $$\cdot$$ or $$+$$, because those already mean multiplication and addition.

The two-way statement $$A \Leftrightarrow B$$ is true when $$A$$ and $$B$$ have the same value. XOR is its opposite, and "if P, then Q" is false only when P is true and Q is false.

| $$P$$ | $$Q$$ | If P, then Q |
| --- | --- | --- |
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

## Binary numbers and XOR

Computers store a letter as a **byte**, eight bits. **XOR**, written $$\oplus$$, compares two bits and gives 1 when they differ.

| $$p$$ | $$k$$ | $$p \oplus k$$ |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

XOR is true when exactly one of the two bits is true. In terms of the connectives above:

$$
A \oplus B = (A \lor B) \land \neg (A \land B) = \neg (A \Leftrightarrow B)
$$

Read it as "A XOR B is: A or B, but not both, which is also: A and B are not the same".

XOR obeys four laws:

| Law | Written | Why it matters |
| --- | --- | --- |
| Commutative | $$A \oplus B = B \oplus A$$ | The order of message and key does not matter |
| Associative | $$(A \oplus B) \oplus C = A \oplus (B \oplus C)$$ | Brackets can be moved |
| Identity | $$A \oplus 0 = A$$ | XOR with zero changes nothing |
| Self-inverse | $$A \oplus A = 0$$ | A value cancels itself |

Applying the same key twice cancels out, which is why one operation both encrypts and decrypts.

The laws show why:

$$
(p \oplus k) \oplus k = p \oplus (k \oplus k) = p \oplus 0 = p
$$

```python
p, k = ord("H"), ord("S")
print(format(p, "08b"))  # 01001000
print(format(p ^ k, "08b"))  # 00011011
print(chr((p ^ k) ^ k))  # H
```

## Exponents and logarithms

An **exponential function** repeats multiplication, with a fixed base and a changing exponent: $$2^n$$. Key spaces grow this way. Each extra bit of key doubles the number of keys, which is why $$2^{128}$$ is so much bigger than $$2^{64}$$.

A **logarithm** is the inverse of an exponential. $$\log_2 N$$ answers "what power of 2 gives $$N$$?", so it counts the **bits** needed to number $$N$$ keys:

$$
\log_2 (2^{256}) = 256
$$

Read it as "log base 2 of 2 to the power 256 is 256". A key space that is not a power of 2 gives a fraction: the 312 Affine keys are worth about 8.3 bits, because $$2^8 = 256$$ is too few and $$2^9 = 512$$ is more than needed.

```python
from math import log2

print(2 ** 10)  # 1024
print(log2(1024))  # 10.0
print(log2(2 ** 256))  # 256.0
print(round(log2(312), 2))  # 8.29
print(2 ** 128)  # 340282366920938463463374607431768211456
```

Bits of key space are not the same as bits of strength. [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) keys are 2048 bits long, but the best known attacks factor the number instead of trying every key, so a 2048-bit RSA key is not as strong as 2048 bits of key space would suggest.

## Primes and modular powers

A **prime** number has no divisors except 1 and itself. [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) multiplies two large primes. Multiplying them is quick, but finding them again from the result is believed to be infeasible when they are large enough.

It encrypts with a power taken modulo $$n$$:

$$
c = m^e \bmod n
$$

This is a **power function** of the message $$m$$: the exponent $$e$$ is fixed and the base changes. It is not an exponential function like $$2^n$$, where the base is fixed and the exponent changes.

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

## Check a statement in code

A statement on a cipher page is a claim that can be tested. Here are three of them, tried on one message:

```python
from cipher_tool import decrypt, encrypt

text = "HELLO"
print(decrypt("caesar", encrypt("caesar", text, shift=3), shift=3) == text)  # True
print(encrypt("atbash", encrypt("atbash", text)) == text)  # True
print(encrypt("caesar", text, shift=29) == encrypt("caesar", text, shift=3))  # True
```

A test on one message does not prove a statement for every message. The formula is what proves it, and the test is a quick way to catch a mistake.

## Try it

Work through the [Caesar cipher](../ciphers/classical/substitution/caesar-cipher.md), first by formula and then in code.
