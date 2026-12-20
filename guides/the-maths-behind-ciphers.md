---
description: "Functions, inverses and modular arithmetic, explained with ciphers."
icon: square-root-variable
---

# The maths behind ciphers

Many ciphers are mathematical functions. Once you can read a function, you can read the formula on a cipher page and work it out by hand.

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

## Functions in maths and in code

A Python function may return something different each time you call it. A mathematical function may not. By default, AES, ChaCha20 and RSA add fresh randomness when they encrypt, so the same message and key give different ciphertext. To describe that as a function, the random value has to count as one of the inputs.

## Try it

Work through the [Caesar cipher](../ciphers/classical/substitution/caesar-cipher.md), first by formula and then in code.
