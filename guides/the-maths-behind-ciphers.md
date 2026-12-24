---
description: "Every maths idea behind the ciphers, explained with examples."
icon: square-root-variable
---

# The maths behind ciphers

A cipher is a rule for changing letters into other letters. Maths gives you an exact way to write that rule down, so that you can follow it by hand, test it in code and know whether it can be undone.

## What reading a formula means

Take the Caesar cipher with a shift of 3. In plain words the rule is: "move every letter 3 places forward, and go back to A after Z". The maths way of writing the same rule is a formula:

$$
E(x) = (x + 3) \bmod 26
$$

{% hint style="info" %}
**ⓘ It reads:** “E of x is equal to the quantity x plus 3, modulo 26.”
{% endhint %}

To read a formula, turn each symbol back into a plain phrase. Here it is symbol by symbol, using the letter H:

| Symbol | In plain words | With the letter H |
| --- | --- | --- |
| $$x$$ | The number of the letter you start with. A is 0, B is 1 and Z is 25 | H is 7, so $$x = 7$$ |
| $$+ 3$$ | Move 3 places forward | $$7 + 3 = 10$$ |
| $$\bmod 26$$ | After Z, start again at A. In other words, keep only the remainder after dividing by 26 | $$10 \bmod 26 = 10$$ |
| $$E(x)$$ | The number of the letter you end with | 10 is K |

So the formula says that H becomes K. Try the last letter: Z is 25, and $$25 + 3 = 28$$. The remainder of 28 divided by 26 is 2, which is C. The rule wrapped round from Z to A.

The rule $$E$$ is a **function**: a rule that gives exactly one answer for each input. Put in 7 and you always get 10. Everything on the cipher pages is a function written like this, and this page teaches you to read them, work them out by hand and see why they can be undone.

One introductory maths course defines mathematics as “the study of patterns and structures”, a definition it credits to the American Mathematical Society. In everyday words, maths looks for what repeats (patterns) and how things fit together (structures). Ciphers have both:

* **A pattern: one rule for every letter.** You never need a separate instruction for each letter. "Move 3 places" covers every letter of a message, however long it is.
* **A structure: a way back.** Every cipher rule has a matching rule that undoes it. "Move 3 places forward" is undone by "move 3 places back". The undoing rule is called the **inverse**, and using it is exactly what decryption is. A rule with no inverse would scramble a message for good.

Every idea on this page is one that the library really uses. Each is shown on a real cipher, with a worked example that you can run yourself.

## How to use this page

| If you want to… | Do this |
| --- | --- |
| **Review** quickly | Find your cipher in [Which ideas each cipher uses](#which-ideas-each-cipher-uses), then read only the sections it links to |
| **Follow one cipher** (walkthrough) | Open the cipher page and read its tabs in order: Notation, Formula, Statement, Solution. Follow a link here when a term is new. For a guided example, go to [Try it](#try-it) |
| **Study** the maths | Follow the [study path](#the-study-path) from Stage 1 to Stage 8. Each stage builds on the one before |
| **Look something up** | Use the [symbol reference](#symbol-reference) for any sign, or the contents list for an idea |

Every formula is followed by a box that starts with ⓘ. It says the formula aloud in words, so you can check that you have read it correctly.

Every Python example on this page is run by the documentation checks and prints what its comment shows.

## The study path

| Stage | You will learn to | Sections | Used by |
| --- | --- | --- | --- |
| 1. The language of maths | read any formula on a cipher page | [Sets: the alphabet and the keys](#sets-the-alphabet-and-the-keys), [What is a function?](#what-is-a-function), [Domain, codomain and range](#domain-codomain-and-range), [How to read a formula](#how-to-read-a-formula), [Notation, formulas and statements](#notation-formulas-and-statements) | All ciphers |
| 2. Letters as numbers | turn a message into numbers, shift them and wrap round | [Letters as numbers](#letters-as-numbers), [Modular arithmetic](#modular-arithmetic), [Subtraction modulo 26](#subtraction-modulo-26) | Caesar, Vigenère, Beaufort, Autokey |
| 3. Undoing a rule | say why decryption works, and when it cannot | [Inverse functions: how decryption works](#inverse-functions-how-decryption-works), [Linear functions](#linear-functions), [Greatest common divisor and coprime numbers](#greatest-common-divisor-and-coprime-numbers), [Modular inverse](#modular-inverse), [Solving a linear equation](#solving-a-linear-equation) | Atbash, Affine |
| 4. Order and position | follow repeating keys, zigzags and grids | [Sequences and indices](#sequences-and-indices), [Periodic functions](#periodic-functions), [Permutations](#permutations), [Grids, rows and columns](#grids-rows-and-columns) | Vigenère, Autokey, Rail Fence, Columnar |
| 5. Counting keys | work out how many keys a cipher has | [Counting keys and counting letters](#counting-keys-and-counting-letters) | Affine, Vigenère, Columnar and the modern ciphers |
| 6. Powers and primes | read key sizes in bits and follow the idea behind RSA | [Exponents and logarithms](#exponents-and-logarithms), [Primes and modular powers](#primes-and-modular-powers) | RSA, and the key sizes of AES |
| 7. Logic, bits and bytes | follow XOR and see how data is stored | [Logic: true, false and statements](#logic-true-false-and-statements), [Binary numbers and XOR](#binary-numbers-and-xor), [Bytes, hexadecimal and base64](#bytes-hexadecimal-and-base64) | XOR, AES, ChaCha20 |
| 8. Inside the modern ciphers | see how AES and ChaCha20 are built from the earlier ideas | [Blocks, padding and chaining](#blocks-padding-and-chaining), [Finite fields](#finite-fields), [Add, rotate, XOR](#add-rotate-xor) | AES, ChaCha20, RSA |
| Wrap-up | try it yourself | [Functions in maths and in code](#functions-in-maths-and-in-code), [Check a statement in code](#check-a-statement-in-code), [Try it](#try-it) | All ciphers |

The [symbol reference](#symbol-reference) at the end explains every sign and can be read at any point.

## Which ideas each cipher uses

| Cipher | Maths ideas | Read about it |
| --- | --- | --- |
| [Caesar](../ciphers/classical/substitution/caesar-cipher.md) | Sets, functions, bijections, modular arithmetic, inverses | [Sets](#sets-the-alphabet-and-the-keys), [Functions](#what-is-a-function), [Letters as numbers](#letters-as-numbers), [Modular arithmetic](#modular-arithmetic), [Inverse functions](#inverse-functions-how-decryption-works) |
| [Atbash](../ciphers/classical/substitution/atbash-cipher.md) | Functions that are their own inverse, linear functions | [Inverse functions](#inverse-functions-how-decryption-works), [Linear functions](#linear-functions) |
| [Affine](../ciphers/classical/substitution/affine-cipher.md) | Linear functions and equations, greatest common divisor, modular inverse, counting, inclusion–exclusion, pigeonhole principle | [Linear functions](#linear-functions), [Greatest common divisor](#greatest-common-divisor-and-coprime-numbers), [Modular inverse](#modular-inverse), [Linear equations](#solving-a-linear-equation), [Counting](#counting-keys-and-counting-letters) |
| [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) | Sequences, indices, modular arithmetic, the rule of product | [Sequences](#sequences-and-indices), [Modular arithmetic](#modular-arithmetic), [Counting](#counting-keys-and-counting-letters) |
| [Beaufort](../ciphers/classical/polyalphabetic/beaufort-cipher.md) | Subtraction modulo 26, self-inverse functions, the rule of product | [Subtraction modulo 26](#subtraction-modulo-26), [Inverse functions](#inverse-functions-how-decryption-works), [Counting](#counting-keys-and-counting-letters) |
| [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md) | Sequences defined from earlier terms, piecewise functions | [Sequences](#sequences-and-indices), [Modular arithmetic](#modular-arithmetic) |
| [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) | Permutations, periodic functions | [Permutations](#permutations), [Periodic functions](#periodic-functions) |
| [Columnar](../ciphers/classical/transposition/columnar-transposition.md) | Permutations, factorials, rounding down, grids | [Permutations](#permutations), [Grids](#grids-rows-and-columns), [Counting](#counting-keys-and-counting-letters) |
| [XOR](../ciphers/modern/symmetric/xor-cipher.md) | Binary numbers, Boolean logic, the laws of XOR, bytes and hexadecimal | [Logic](#logic-true-false-and-statements), [XOR](#binary-numbers-and-xor), [Bytes and base64](#bytes-hexadecimal-and-base64) |
| [AES](../ciphers/modern/symmetric/aes-cipher.md) | Blocks, padding, chaining, finite fields, powers of 2, bytes and base64 | [Blocks and padding](#blocks-padding-and-chaining), [Finite fields](#finite-fields), [Exponents](#exponents-and-logarithms), [Bytes and base64](#bytes-hexadecimal-and-base64) |
| [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) | Modular addition, bit rotation, XOR, bytes and base64 | [Add, rotate, XOR](#add-rotate-xor), [XOR](#binary-numbers-and-xor), [Bytes and base64](#bytes-hexadecimal-and-base64) |
| [RSA](../ciphers/modern/asymmetric/rsa-cipher.md) | Prime numbers, power functions, modular powers, Euler's totient, the modular inverse of an exponent, message blocks | [Primes and powers](#primes-and-modular-powers), [Modular inverse](#modular-inverse), [Blocks and padding](#blocks-padding-and-chaining) |

An idea that several ciphers use, such as modular arithmetic or XOR, is explained once and linked from each of them.

## Sets: the alphabet and the keys

> **Stage 1 of 8: The language of maths.** By the end of this stage you can read any formula on a cipher page.

A **set** is a collection of different items, written in curly brackets. The alphabet is a set:

$$
A = \{A, B, C, \dots, Z\}
$$

{% hint style="info" %}
**ⓘ It reads:** “A is the set containing A, B, C, and so on up to Z.”
{% endhint %}

| Written | Read as |
| --- | --- |
| $$x \in A$$ | x is an element of A: x is one of the letters |
| $$\lvert A \rvert = 26$$ | the size of A is 26 |
| $$\forall x \in A$$ | for every x in A |
| $$\{a \mid 1 \le a \le 25\}$$ | the set of all a such that a is between 1 and 25 |
| $$\mathbb{Z}$$ | the integers: whole numbers, including negative ones |
| $$\mathbb{N}$$ | the natural numbers: 0, 1, 2, and so on |

The last form is called **set-builder notation**. It describes a set by a rule instead of listing it. The values of $$a$$ that the [Affine cipher](../ciphers/classical/substitution/affine-cipher.md) accepts form a set:

$$
\{a \mid 1 \le a \le 25 \text{ and } \gcd(a, 26) = 1\}
$$

{% hint style="info" %}
**ⓘ It reads:** “the set of all a such that a is between 1 and 25 and the greatest common divisor of a and 26 is 1.”
{% endhint %}

The word "gcd" stands for the greatest common divisor. For now, read it as "the largest number that divides both". [Stage 3](#greatest-common-divisor-and-coprime-numbers) explains it.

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

{% hint style="info" %}
**ⓘ It reads:** “y equals f of x.”
{% endhint %}

| Symbol | Name | Meaning |
| --- | --- | --- |
| $$x$$ | input, argument or independent variable | What you put in |
| $$f$$ | the function | The rule |
| $$y$$ | output, value or dependent variable | What comes out. It depends on $$x$$ |

$$f(x)$$ does **not** mean $$f$$ multiplied by $$x$$. It means the result of applying the rule $$f$$ to $$x$$.

The letters are only names. $$f(x) = x + 3$$ and $$g(r) = r + 3$$ describe the same rule.

A function can also be written as a list of **ordered pairs**, input first. Caesar with a shift of 3 starts $$(0, 3), (1, 4), (2, 5), \dots$$ and no input appears in two pairs.

## Domain, codomain and range

$$
f: X \to Y
$$

{% hint style="info" %}
**ⓘ It reads:** “f maps X to Y. In words: f takes its inputs from X and gives outputs in Y.”
{% endhint %}

| Term | Meaning | In the Caesar cipher |
| --- | --- | --- |
| Domain $$X$$ | Every allowed input | The numbers 0 to 25 |
| Codomain $$Y$$ | Where outputs may land | The numbers 0 to 25 |
| Range | The outputs you actually get | All of 0 to 25 |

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
| $$\lvert A \rvert$$ | the size of the set A |
| $$n!$$ | n factorial |
| $$P \Rightarrow Q$$ | if P, then Q |
| $$P \Leftrightarrow Q$$ | P if and only if Q |
| $$\neg P$$ | not P |
| $$P \land Q$$ | P and Q |
| $$P \lor Q$$ | P or Q |

A longer list, with the matching Python for each sign, is in the [symbol reference](#symbol-reference).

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

## Letters as numbers

> **Stage 2 of 8: Letters as numbers.** By the end of this stage you can turn a message into numbers, shift them and wrap round from Z to A.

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

{% hint style="info" %}
**ⓘ It reads:** “E of x is x plus 3 when x is between 0 and 22, and x minus 23 when x is between 23 and 25.”
{% endhint %}

Both pieces give the same result as $$(x + 3) \bmod 26$$.

## Subtraction modulo 26

[Beaufort](../ciphers/classical/polyalphabetic/beaufort-cipher.md) subtracts the letter from the key, $$(k - x) \bmod 26$$, and decrypting [Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) subtracts the key, $$(y - k) \bmod 26$$. Either can go below zero. The remainder rule still applies: add 26 until the result is between 0 and 25.

For example, take the letter L (11) and the key letter K (10). Then $$10 - 11 = -1$$, and $$-1 + 26 = 25$$, which is Z.

Subtraction is not commutative: $$k - x$$ and $$x - k$$ are different. Swapping them gives a different cipher, so the order in the formula matters.

```python
print((10 - 11) % 26)  # 25
print((11 - 10) % 26)  # 1
```

Beaufort undoes itself because subtracting from the key twice returns the letter:

$$
k - (k - x) = x
$$

{% hint style="info" %}
**ⓘ It reads:** “k minus the quantity k minus x is equal to x.”
{% endhint %}

## Inverse functions: how decryption works

> **Stage 3 of 8: Undoing a rule.** By the end of this stage you can say why decryption works, and why some keys cannot be used.

Encryption is a function $$E$$. Decryption is its **inverse** $$D$$, the function that undoes it:

$$
D(E(x)) = x
$$

{% hint style="info" %}
**ⓘ It reads:** “D of E of x is equal to x. In words: encrypt x, decrypt the result, and you get x back.”
{% endhint %}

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

{% hint style="info" %}
**ⓘ It reads:** “f of x is a times x plus b.”
{% endhint %}

The coefficient $$a$$ is the **slope** and the constant $$b$$ is the **offset**. The three substitution ciphers are all linear functions followed by $$\bmod 26$$:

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

{% hint style="info" %}
**ⓘ It reads:** “a times a inverse, modulo n, is equal to 1.”
{% endhint %}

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

{% hint style="info" %}
**ⓘ It reads:** “if 3x plus 2 is equal to 11, then 3x is equal to 9, so x is equal to 3.”
{% endhint %}

The last step divides both sides by 3. Modulo 26 there is no division, so you multiply by the modular inverse instead. To decrypt R (17) with $$a = 5$$ and $$b = 8$$:

$$
5x + 8 = 17 \;\Rightarrow\; 5x = 9 \;\Rightarrow\; x = 21 \cdot 9 \bmod 26 = 7
$$

{% hint style="info" %}
**ⓘ It reads:** “if 5x plus 8 is equal to 17, then 5x is equal to 9, so x is equal to 21 times 9, modulo 26, which is 7.”
{% endhint %}

and 7 is H. This is the step the [Affine cipher](../ciphers/classical/substitution/affine-cipher.md) page works through for every letter.

```python
print((21 * (17 - 8)) % 26)  # 7
```

## Sequences and indices

> **Stage 4 of 8: Order and position.** By the end of this stage you can follow a repeating key, a zigzag and a grid.

A message is a **sequence**: $$x_0, x_1, x_2, \dots$$ The small number is the **index**, and here it starts at 0.

A keyword of length $$n$$ repeats by taking the index modulo $$n$$:

$$
k_i = w_{i \bmod n}
$$

{% hint style="info" %}
**ⓘ It reads:** “k sub i is equal to w sub the quantity i modulo n. In words: the keyword repeats.”
{% endhint %}

[Vigenère](../ciphers/classical/polyalphabetic/vigenere-cipher.md) and [XOR](../ciphers/modern/symmetric/xor-cipher.md) repeat their keys this way. [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md) builds its key stream from earlier letters of the message. It is a **piecewise** function: one rule for the first letters and another for the rest.

## Periodic functions

A function is **periodic** with period $$P$$ if its output repeats every $$P$$ steps:

$$
f(i + P) = f(i)
$$

{% hint style="info" %}
**ⓘ It reads:** “f of i plus P is equal to f of i.”
{% endhint %}

The remainder $$i \bmod P$$ is periodic: it counts $$0, 1, \dots, P - 1$$ and then starts again. A repeating keyword is periodic too, with the length of the keyword as its period.

[Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) uses this to follow a zigzag. With $$r$$ rails, one trip down and back up takes $$P = 2(r - 1)$$ steps. The position inside the trip is $$t = i \bmod P$$. On the way down the rail is $$t$$. On the way up it is the mirror image, $$P - t$$. The smaller of the two is always the right rail:

$$
rail(i) = \min(t,\ P - t)
$$

{% hint style="info" %}
**ⓘ It reads:** “the rail of i is equal to the smaller of t and P minus t.”
{% endhint %}

```python
rails = 3
P = 2 * (rails - 1)
print([min(i % P, P - i % P) for i in range(11)])  # [0, 1, 2, 1, 0, 1, 2, 1, 0, 1, 2]
```

The list goes down the rails and back up, and repeats every $$P = 4$$ steps.

## Permutations

A **permutation** rearranges items without changing them. [Rail Fence](../ciphers/classical/transposition/rail-fence-cipher.md) and [Columnar transposition](../ciphers/classical/transposition/columnar-transposition.md) are permutations of the message.

$$n$$ different items can be arranged in $$n!$$ ways, read "n factorial": $$n! = 1 \cdot 2 \cdot 3 \cdots n$$.

```python
from math import factorial

print(factorial(3))  # 6
print(factorial(10))  # 3628800
```

## Grids, rows and columns

[Columnar transposition](../ciphers/classical/transposition/columnar-transposition.md) writes the text into a grid that is $$w$$ characters wide, where $$w$$ is the length of the keyword. Position $$i$$ lands in:

| Part | Formula | Python |
| --- | --- | --- |
| Row | $$\lfloor i / w \rfloor$$ | `i // w` |
| Column | $$i \bmod w$$ | `i % w` |

$$\lfloor x \rfloor$$ means "round down to a whole number". With $$w = 3$$, position 7 is in row $$\lfloor 7 / 3 \rfloor = 2$$ and column $$7 \bmod 3 = 1$$.

The grid needs $$\lceil n / w \rceil$$ rows for $$n$$ characters. $$\lceil x \rceil$$ means "round up". Ten characters in a grid 3 wide need 4 rows, which hold 12 characters, so the last 2 cells are filled with padding.

```python
from math import ceil

print(7 // 3)  # 2
print(7 % 3)  # 1
print(divmod(7, 3))  # (2, 1)
print(ceil(10 / 3))  # 4
print(4 * 3 - 10)  # 2
```

## Counting keys and counting letters

> **Stage 5 of 8: Counting keys.** By the end of this stage you can work out how many keys a cipher has, and why a bigger number is not always safer.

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

{% hint style="info" %}
**ⓘ It reads:** “the size of the union is the size of the first set plus the size of the second, minus the size of the overlap.”
{% endhint %}

The rest are coprime to 26, by the difference rule: $$26 - 14 = 12$$.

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

## Exponents and logarithms

> **Stage 6 of 8: Powers and primes.** By the end of this stage you can read key sizes in bits and follow why RSA decrypts.

An **exponential function** repeats multiplication, with a fixed base and a changing exponent: $$2^n$$. Key spaces grow this way. Each extra bit of key doubles the number of keys, which is why $$2^{128}$$ is so much bigger than $$2^{64}$$.

A **logarithm** is the inverse of an exponential. $$\log_2 N$$ answers "what power of 2 gives $$N$$?", so it counts the **bits** needed to number $$N$$ keys:

$$
\log_2 (2^{256}) = 256
$$

{% hint style="info" %}
**ⓘ It reads:** “log base 2 of 2 to the power 256 is 256.”
{% endhint %}

A key space that is not a power of 2 gives a fraction: the 312 Affine keys are worth about 8.3 bits, because $$2^8 = 256$$ is too few and $$2^9 = 512$$ is more than needed.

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

{% hint style="info" %}
**ⓘ It reads:** “c is equal to m to the power e, modulo n.”
{% endhint %}

This is a **power function** of the message $$m$$: the exponent $$e$$ is fixed and the base changes. It is not an exponential function like $$2^n$$, where the base is fixed and the exponent changes.

```python
print(pow(7, 3, 55))  # 13
print(pow(13, 27, 55))  # 7
```

### Why RSA decrypts

Count the numbers from 1 to $$n$$ that are coprime to $$n$$, as was done for 26 in the [Affine cipher](../ciphers/classical/substitution/affine-cipher.md). This count is written $$\varphi(n)$$, "phi of n", and is called **Euler's totient**. For $$n = pq$$ with two different primes, $$\varphi(n) = (p - 1)(q - 1)$$. For $$n = 55$$ it is $$4 \cdot 10 = 40$$.

**Euler's theorem** says that if $$m$$ is coprime to $$n$$, then $$m^{\varphi(n)} \bmod n = 1$$. The private exponent $$d$$ is the modular inverse of $$e$$, but modulo $$\varphi(n)$$ instead of 26, so $$e \cdot d = 1 + k \varphi(n)$$ for some whole number $$k$$. Then:

$$
m^{e d} \bmod n = m \cdot \left(m^{\varphi(n)}\right)^k \bmod n = m \cdot 1 \bmod n = m
$$

{% hint style="info" %}
**ⓘ It reads:** “m to the power e times d, modulo n, is m times, m to the power phi of n, all to the power k, which is m times 1, which is m.”
{% endhint %}

The steps above are for $$m$$ coprime to $$n$$. The result also holds for every $$m$$ when $$n$$ is a product of two different primes, which is how RSA is used.

```python
from math import gcd

print(sum(1 for m in range(1, 56) if gcd(m, 55) == 1))  # 40
print(pow(7, 40, 55))  # 1
print(pow(3, -1, 40))  # 27
print(pow(pow(7, 3, 55), 27, 55))  # 7
```

## Logic: true, false and statements

> **Stage 7 of 8: Logic, bits and bytes.** By the end of this stage you can follow XOR and see how data is written as bytes.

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

{% hint style="info" %}
**ⓘ It reads:** “A XOR B is: A or B, but not both, which is also: A and B are not the same.”
{% endhint %}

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

{% hint style="info" %}
**ⓘ It reads:** “p XOR k, XOR k, is equal to p XOR the quantity k XOR k, which is p XOR 0, which is p.”
{% endhint %}

```python
p, k = ord("H"), ord("S")
print(format(p, "08b"))  # 01001000
print(format(p ^ k, "08b"))  # 00011011
print(chr((p ^ k) ^ k))  # H
```

## Bytes, hexadecimal and base64

Computers store text as **bytes**. A byte is 8 bits, so it holds one of $$2^8 = 256$$ values, from 0 to 255. The letter H is stored as the number 72, which is `01001000` in binary.

The ciphers show their output as text in one of two encodings:

| Encoding | Bits in each character | Characters used | Shown by |
| --- | --- | --- | --- |
| Hexadecimal | 4 | 0 to 9 and a to f | [XOR](../ciphers/modern/symmetric/xor-cipher.md) |
| Base64 | 6 | A to Z, a to z, 0 to 9, `+` and `/` | [AES](../ciphers/modern/symmetric/aes-cipher.md) and [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) |

A byte is always two hexadecimal characters, so `1b` is the byte $$1 \cdot 16 + 11 = 27$$, or `00011011`. Base64 takes 3 bytes (24 bits) at a time and writes them as 4 characters (4 times 6 bits). So $$n$$ bytes become $$4 \lceil n / 3 \rceil$$ characters.

```python
import base64

print(ord("H"))  # 72
print(hex(72))  # 0x48
print(format(72, "08b"))  # 01001000
print(format(0x1B, "08b"))  # 00011011
print(len(base64.b64encode(bytes(32))))  # 44
print(len(base64.b64encode(bytes(27))))  # 36
```

These are the sizes on the [AES](../ciphers/modern/symmetric/aes-cipher.md) and [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) pages: 32 bytes give 44 characters and 27 bytes give 36.

## Blocks, padding and chaining

> **Stage 8 of 8: Inside the modern ciphers.** By the end of this stage you can see how AES and ChaCha20 are built from the earlier ideas.

[AES](../ciphers/modern/symmetric/aes-cipher.md) is a **block cipher**: it works on blocks of 16 bytes. A message rarely fills a whole number of blocks, so the last one is **padded**. With PKCS7 padding, the cipher adds $$n$$ bytes that each hold the value $$n$$, where:

$$
n = 16 - (\text{length} \bmod 16)
$$

{% hint style="info" %}
**ⓘ It reads:** “n is equal to 16 minus the length modulo 16.”
{% endhint %}

If the length is already a multiple of 16, then $$n = 16$$ and a whole extra block is added. That way the last byte always says how many bytes to remove. The number of blocks is $$\lceil (\text{length} + n) / 16 \rceil$$.

```python
from math import ceil

print(16 - 11 % 16)  # 5
print(16 - 16 % 16)  # 16
print(ceil((11 + 5) / 16))  # 1
print(ceil((16 + 16) / 16))  # 2
```

**Chaining.** If every block were encrypted on its own, two equal blocks would give two equal ciphertext blocks. In CBC mode, each plaintext block is XOR-ed with the ciphertext block before it, and the first with a random starting block, the $$IV$$. Decrypting uses the same earlier blocks, so each block depends on the one before it. This is a sequence defined from earlier terms, like the key stream in [Autokey](../ciphers/classical/polyalphabetic/autokey-cipher.md).

**Stream ciphers** such as [ChaCha20](../ciphers/modern/symmetric/chacha20-cipher.md) have no blocks and no padding. They make a key stream as long as the message and XOR it in, so the output is exactly as long as the input.

[RSA](../ciphers/modern/asymmetric/rsa-cipher.md) splits long messages into blocks too, but by size: a 2048-bit key holds 190 bytes per block, so a 200-byte message needs $$\lceil 200 / 190 \rceil = 2$$ blocks.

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

> **Wrap-up.** Put the ideas together and try them on the library.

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

Work through the [Caesar cipher](../ciphers/classical/substitution/caesar-cipher.md), first by formula and then in code. This walkthrough uses the message `HELLO` and a shift of 3. Every number is one that you can check yourself.

{% stepper %}
{% step %}
### Turn the letters into numbers
A is 0 and Z is 25, so `HELLO` becomes 7, 4, 11, 11, 14.

```python
print([ord(letter) - ord("A") for letter in "HELLO"])  # [7, 4, 11, 11, 14]
```
{% endstep %}

{% step %}
### Apply the formula to each number
Add the shift, then keep the remainder modulo 26: $$E(x) = (x + 3) \bmod 26$$.

```python
print([(x + 3) % 26 for x in [7, 4, 11, 11, 14]])  # [10, 7, 14, 14, 17]
```
{% endstep %}

{% step %}
### Turn the numbers back into letters
10 is K, 7 is H, 14 is O and 17 is R.

```python
print("".join(chr(x + ord("A")) for x in [10, 7, 14, 14, 17]))  # KHOOR
```
{% endstep %}

{% step %}
### Undo it with the inverse
Decryption subtracts the shift: $$D(y) = (y - 3) \bmod 26$$. Applying it to 10, 7, 14, 14 and 17 gives back 7, 4, 11, 11 and 14.

```python
print([(y - 3) % 26 for y in [10, 7, 14, 14, 17]])  # [7, 4, 11, 11, 14]
```
{% endstep %}

{% step %}
### Check it against the library
The library gives the same answers, and decrypting returns the original message.

```python
from cipher_tool import decrypt, encrypt

print(encrypt("caesar", "HELLO", shift=3))  # KHOOR
print(decrypt("caesar", "KHOOR", shift=3))  # HELLO
```

For the full working, with every letter in a table, open the Solution tab on the [Caesar cipher](../ciphers/classical/substitution/caesar-cipher.md) page.
{% endstep %}
{% endstepper %}

## Symbol reference

Every sign used on the cipher pages, grouped by what it does. **Read as** is what to say aloud. **In Python** is the matching code where one exists. To look up a sign you have only seen written, find its group first.

### Sets and membership

| Symbol | Read as | Meaning in this project | In Python |
| --- | --- | --- | --- |
| $$\{A, B, C\}$$ | the set containing A, B and C | A collection of different items. Order does not matter | `{"A", "B", "C"}` |
| $$x \in A$$ | x is an element of A, or x belongs to A | x is one of the letters. $$H \in A$$ is true | `x in A` |
| $$x \notin A$$ | x is not an element of A | $$! \notin A$$: a mark that is not a letter, so Caesar leaves it unchanged | `x not in A` |
| $$\forall$$ | for every, or for all | $$\forall x \in A$$ means "for every letter x" | `all(...)` |
| $$\lvert A \rvert$$ | the size of A | The number of items in A. Here $$\lvert A \rvert = 26$$ | `len(A)` |
| $$\{a \mid \dots\}$$ | the set of all a such that … | Set-builder notation. The bar means "such that" | `{a for a in ... if ...}` |
| $$\cup$$ | union | Items in either set | `A.union(B)` |
| $$\cap$$ | intersection | Items in both sets | `A.intersection(B)` |
| $$A \times B$$ | the Cartesian product of A and B | Every pair $$(a, b)$$. It has $$\lvert A \rvert \cdot \lvert B \rvert$$ pairs | `itertools.product(A, B)` |
| $$\mathbb{N}$$, $$\mathbb{Z}$$ | the natural numbers, the integers | 0, 1, 2, … and the same with negative numbers. A Caesar shift is in $$\mathbb{Z}$$ | `int` |
| $$\dots$$ | and so on | The pattern continues | none |

### Functions and positions

| Symbol | Read as | Meaning in this project | In Python |
| --- | --- | --- | --- |
| $$f(x)$$ | f of x | The output of the rule $$f$$ for the input $$x$$. It is not $$f$$ times $$x$$ | `f(x)` |
| $$f: X \to Y$$ | f maps X to Y | $$X$$ is the domain, the allowed inputs. $$Y$$ is the codomain, where outputs land | `def f(x: int) -> int` |
| $$E$$, $$D$$ | E and D | Encryption and decryption | `encrypt`, `decrypt` |
| $$D(E(x))$$ | D of E of x | Encrypt first, then decrypt the result. The innermost brackets are worked out first | `decrypt(encrypt(x))` |
| $$(x, y)$$ | the pair x, y | An ordered pair: the input, then its output | `(x, y)` |
| $$a^{-1}$$ | the inverse of a | In a cipher, the number with $$a \cdot a^{-1} \bmod 26 = 1$$ | `pow(a, -1, 26)` |
| $$x_i$$ | x sub i | Item number $$i$$ of a list, counting from 0 | `x[i]` |
| $$x_{i-1}$$ | x sub i minus 1 | The item just before item $$i$$. Braces group everything in the subscript | `x[i - 1]` |

### Arithmetic, rounding and counting

| Symbol | Read as | Meaning in this project | In Python |
| --- | --- | --- | --- |
| $$+$$, $$-$$ | plus, minus | Moving along the alphabet | `+`, `-` |
| $$\cdot$$, $$\times$$ | times | Multiplication. A dot is used so it is not mistaken for the letter x | `*` |
| $$\dfrac{a}{b}$$ | a divided by b | Division | `/` |
| $$a^b$$ | a to the power b | $$a$$ multiplied by itself $$b$$ times | `a ** b` |
| $$a \bmod n$$ | a modulo n | The remainder after dividing $$a$$ by $$n$$. Always between 0 and $$n - 1$$ | `a % n` |
| $$a \equiv b \pmod n$$ | a is congruent to b modulo n | Some books write this for "equal after taking the remainder". These pages write $$=$$ and put $$\bmod$$ in the formula instead | `a % n == b % n` |
| $$\lfloor x \rfloor$$ | the floor of x, or x rounded down | $$\lfloor 7 / 3 \rfloor = 2$$ | `7 // 3` |
| $$\lceil x \rceil$$ | the ceiling of x, or x rounded up | $$\lceil 10 / 3 \rceil = 4$$ | `math.ceil(x)` |
| $$\min(a, b)$$ | the smaller of a and b | Picks the rail in Rail Fence | `min(a, b)` |
| $$\gcd(a, b)$$ | the greatest common divisor of a and b | The largest number that divides both | `math.gcd(a, b)` |
| $$n!$$ | n factorial | $$1 \cdot 2 \cdots n$$, the ways to arrange $$n$$ different items | `math.factorial(n)` |
| $$P(n, k)$$ | the arrangements of k items chosen from n | $$n! / (n - k)!$$. Order matters | `math.perm(n, k)` |
| $$\varphi(n)$$ | phi of n, Euler's totient | How many numbers from 1 to $$n$$ are coprime to $$n$$. $$\varphi(55) = 40$$ | counted with `math.gcd` |
| $$\log_2 x$$ | log base 2 of x | The power of 2 that gives $$x$$ | `math.log2(x)` |

### Comparison

| Symbol | Read as | Meaning in this project | In Python |
| --- | --- | --- | --- |
| $$=$$ | is equal to | Both sides have the same value | `==` |
| $$\neq$$ | is not equal to | $$\gcd(a, 26) \neq 1$$ means $$a$$ shares a factor with 26 | `!=` |
| $$<$$, $$>$$ | is less than, is greater than | $$i < m$$ picks the first letters of an Autokey message | `<`, `>` |
| $$\le$$, $$\ge$$ (also written $$\geq$$) | is less than or equal to, is greater than or equal to | $$1 \le a \le 25$$ means "a is between 1 and 25, including both" | `<=`, `>=` |

### Logic and statements

| Symbol | Read as | Meaning in this project | In Python |
| --- | --- | --- | --- |
| $$\neg A$$ | not A | True when $$A$$ is false | `not A` |
| $$A \land B$$ | A and B | True when both are true | `A and B` |
| $$A \lor B$$ | A or B | True when at least one is true | `A or B` |
| $$A \oplus B$$ | A XOR B | True when exactly one is true. On bytes, it is done bit by bit | `A ^ B` |
| $$P \Rightarrow Q$$ | if P, then Q, or P implies Q | The form of every Statement tab | `(not P) or Q` |
| $$P \Leftrightarrow Q$$ | P if and only if Q | Both $$P \Rightarrow Q$$ and $$Q \Rightarrow P$$ | `P == Q` |

### How a formula is laid out

| What you see | Read as | Meaning in this project | In Python |
| --- | --- | --- | --- |
| A large brace with one line per case, written `\begin{cases} ... \end{cases}` | a piecewise function | Use the line whose condition is true, as in Autokey | `if`, `elif`, `else` |
| $$\quad$$, $$\qquad$$ | a gap | A small or a large space. It separates several formulas on one line, as in $$P = 2(rails - 1) \qquad t = i \bmod P$$ | none |
| $$\left( \dots \right)$$ | ordinary brackets | Brackets drawn tall enough to hold what is inside. Read them as normal brackets | `( )` |
| $$\text{and}$$ | plain words | Words inside a formula, such as "and" or "for some" | none |

### Reading a sentence of symbols

Read from left to right. When brackets are nested, work from the inside out. Here is the claim every cipher in this library makes:

$$
\forall x \in A,\ D(E(x)) = x
$$

{% hint style="info" %}
**ⓘ It reads:** “for every x in the alphabet, D of E of x is equal to x. In words: decrypting the encryption of any letter gives that letter back.”
{% endhint %}

| Piece | Read as |
| --- | --- |
| $$\forall x \in A$$ | for every letter x in the alphabet |
| $$E(x)$$ | encrypt x |
| $$D(E(x))$$ | then decrypt the result |
| $$= x$$ | and you get x back |

The Vigenère and XOR pages combine a subscript with a remainder:

$$
x_i \oplus k_{i \bmod n}
$$

{% hint style="info" %}
**ⓘ It reads:** “x sub i XOR k sub the quantity i modulo n. In words: XOR message item i with key item i modulo n.”
{% endhint %}

| Piece | Read as |
| --- | --- |
| $$x_i$$ | item number i of the message |
| $$k_{i \bmod n}$$ | the key item at position i modulo n, so the key repeats |
| $$\oplus$$ | XOR the two |

Several of these signs have a direct Python form, and you can check them there:

```python
from math import factorial, gcd, perm

alphabet = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
print("H" in alphabet)  # True
print("!" in alphabet)  # False
print(len(alphabet))  # 26
print(len({1, 2, 3}.union({3, 4})))  # 4
print(len({1, 2, 3}.intersection({3, 4})))  # 1
print(-1 % 26)  # 25
print(7 ^ 3)  # 4
print(gcd(8, 26))  # 2
print(factorial(4))  # 24
print(perm(26, 2))  # 650
```
