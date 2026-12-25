---
title: "Wolfram Language 15: a correctness audit"
lang: en
ru: /ru/math/wolfram/
description: "Fourteen defects of Mathematica 15.0.0 with a reproducer each: wrong values of Gamma, Beta and ComplexExpand without a message, a boundary-value problem without a solution that gets one, missing eigenvalues, a computation that no time limit stops."
---

# Wolfram Language 15: a correctness audit

[Mathematics](/math/) · [Research tools](/math/tools/) · [Back to main page](/)

*19 December 2026; number 14 added on 26 December.* We found fourteen defects in the Wolfram Language while checking
[wlr](/math/tools/wlr/), our own interpreter of the language, against it. Six give a wrong
result with no message. Four give a wrong result with a message that does not say so or
names another cause. One is a computation that does not obey a time limit, and three are places
where the system contradicts itself.

Each one was run again for this page in a fresh kernel, and each is compared with something
that does not depend on our program. All the inputs are in one script,
[findings.wls](/math/wolfram/findings.wls).

| # | Where | What happens | Message |
|---|---|---|---|
| [1](#f1) | `Gamma[a, z]` | wrong value for large imaginary `z` | none |
| [2](#f2) | `Beta[a, b]` | `1.` in place of 5.6·10⁻⁹ | none |
| [3](#f3) | `ComplexExpand` | wrong logarithm and arctangent | none |
| [4](#f4) | `NDSolve` | returns a solution where there is none | none |
| [5](#f5) | `Eigenvalues`, sparse | skips eigenvalues that were asked for | none |
| [6](#f6) | `NDSolve`, high precision | loses nine digits between steps | none |
| [7](#f7) | exact powers | `(2/3)^(10^20)` is an overflow | wrong cause |
| [8](#f8) | machine powers | `0.1^-400` is infinite | wrong cause |
| [9](#f9) | `NDSolve`, matrix form | breaks a constraint of the system | does not say so |
| [10](#f10) | `PolyGamma`, `Zeta`, `Erfi` | `0.` in place of an ordinary number | does not say so |
| [11](#f11) | `N[Beta[...]]` | ignores `TimeConstrained`, memory grows | none |
| [12](#f12) | `Sort`, `Union` | the result depends on the input order | none |
| [13](#f13) | `InterpolatingFunction` | the same call gives another kind of number | none |
| [14](#f14) | `CovarianceFunction` | wrong at a single lag, right in a list of lags | none |

## Wrong result, no message

### 1. Gamma with a large imaginary argument {#f1}

For the second argument there is an exact formula, Γ(2, z) = (1 + z) e<sup>−z</sup>. At
z = 10²⁰ i it disagrees with the built-in function, although both sides are computed by the
same system:

```
Gamma[2., 1.*^20 I]                      7.6397*^19 + 6.4525*^19 I
(1 + z) Exp[-z] /. z -> 1.*^20 I        -6.4525*^19 + 7.6397*^19 I
```

The error grows with the argument. For `Gamma[2.5, 10.^k I]` against
`N[Gamma[5/2, 10^k I], 17]`:

| k | 2 | 5 | 8 | 11 | 14 | 17 | 20 |
|---|---|---|---|---|---|---|---|
| relative error | 2·10⁻¹⁵ | 4·10⁻¹² | 6·10⁻⁹ | 7·10⁻⁶ | 0.3 % | 185 % | 185 % |

With a large real part as well, the factor e<sup>−Re z</sup> is lost. `Gamma[2.5, 1000. + 1.*^20 I]`
has size 10³⁰; the right size is 10⁻⁴⁰⁴.

### 2. Beta with one large argument {#f2}

For large b, B(1/2, b) is close to √(π/b), with a relative error of about 1/b.

| b | `Beta[0.5, b]` | √(π/b) |
|---|---|---|
| 10¹⁰ | 1.77242·10⁻⁵ | 1.77245·10⁻⁵ |
| 10¹⁵ | 1.125·10⁻⁷ | 5.605·10⁻⁸ |
| 10¹⁷ | 1 | 5.605·10⁻⁹ |
| 10²⁰ | 1 | 1.772·10⁻¹⁰ |

### 3. ComplexExpand of a logarithm {#f3}

`ComplexExpand` treats its variables as real. For `Log[I x]` it returns

```
I Arg[I x] + Log[I Sqrt[x^2]]
```

The second term should be the logarithm of a modulus, but the factor `I` stayed inside it. At
x = 2 the result is `Log[2] + I Pi`, while `Log[2 I]` is `Log[2] + I Pi/2`. For the same reason
`ComplexExpand[Re[Log[I x]]]` is not real. `ArcTan[x + I]` is affected too: at x = 2 the real part
comes out as 1.963 in place of 1.178.

### 4. A boundary-value problem without a solution {#f4}

The equation y″ + 9y = 0 with y(0) = 0 has the solutions c·sin 3x, and all of them are zero at π.
So y(π) = 1 is impossible, and `DSolve` returns `{}`. `NDSolveValue` returns a function without
a message:

```
r = NDSolveValue[{y''[x] + 9 y[x] == 0, y[0] == 0, y[Pi] == 1}, y, {x, 0, Pi}];
r[Pi]     0.586        (the condition asked for 1)
r[1.]     2.16*^6
```

### 5. Missing eigenvalues of sparse matrices {#f5}

Both matrices are block diagonal with 2 × 2 blocks, so their eigenvalues u ± iv are known in
advance. The same call on the dense form of the matrix is right.

* A 100 × 100 matrix, the two eigenvalues of largest real part, by the Arnoldi method with
  `"Criteria" -> "RealPart"`: the sparse form gives 0.98 ± 0.96 i. The right answer is 1 ± 0.1 i.
* A 200 × 200 matrix, the three eigenvalues of least modulus, `Eigenvalues[m, -3]`: the sparse form
  gives 2 ± 0.5 i and 1 + 0.5 i. It omits 1 − 0.5 i, one of the two smallest.

Iterative methods may miss an eigenvalue. Here nothing tells the user that this can have happened.

### 6. Digits lost between the steps {#f6}

The harmonic oscillator as a vector equation, with `WorkingPrecision -> 40` and
`PrecisionGoal -> 27`, compared with cos t:

| where the solution is read | largest error |
|---|---|
| at the steps of the method | 9·10⁻¹⁹ |
| halfway between them | 2·10⁻⁹ |

The solution is accurate only at points that the user does not choose.

## Wrong result, misleading message

### 7. A tiny power reported as an overflow {#f7}

```
(2/3)^(10^20)                  Overflow[]
(2/3)^(10^20) > 10^100         True
(1/3)^(10^20)                  Underflow[]
N[2/3, 20]^(10^20)             Underflow[]
```

A power of a number below 1 is tiny, so the first answer should be `Underflow[]`, like the last two.
The same happens with `N[Exp[-Exp[Exp[50]]], 20]`, which is also `Overflow[]`. The comparison in the
second line can send a program down the wrong branch.

### 8. A negative power of a decimal {#f8}

`0.1^-400` is `ComplexInfinity`, with a message about a division by zero. The value is 10⁴⁰⁰, which
the system can represent: `10.^400` and `0.1^-320` both return numbers.

### 9. A differential-algebraic system in matrix form {#f9}

Take x′ = y + sin t, y′ + 10z′ = x, x′ + y′ + 10z′ = 1 with x(0) = 0, y(0) = 1, z(0) = 0. The last
two equations give x′ + x = 1, so x = 1 − e<sup>−t</sup> and y = e<sup>−t</sup> − sin t. `NDSolve`
was given the system twice, once as `m . v'[t] == s . v[t] + f` with a singular matrix `m` and once
as three equations.

| t | y, matrix form | y, three equations | y, exact |
|---|---|---|---|
| 0.5 | 0.1188 | 0.1271051 | 0.1271051 |
| 1 | −0.4317 | −0.4735915 | −0.4735915 |
| 5 | 1.0357 | 0.9656622 | 0.9656622 |
| 10 | 0.5246 | 0.5440665 | 0.5440665 |

The message for the matrix form only says that a mass matrix method will be used.

### 10. Zero in place of a small number {#f10}

| input | result | right value |
|---|---|---|
| `PolyGamma[1, 1.*^200]` | `0.` | 10⁻²⁰⁰ |
| `Zeta[2., 1.*^200]` | `0.` | 10⁻²⁰⁰ |
| `Erfi[1.*^-200]` | `0.` | 1.128·10⁻²⁰⁰ |

Machine numbers reach down to about 10⁻³⁰⁸, so each right value is an ordinary one. An intermediate
square is too small, and the message about it does not say that the result is lost. At `1.*^160`,
`PolyGamma` returns a number that is wrong in the fifth digit.

## A hang

### 11. A computation that no time limit stops {#f11}

`N[Beta[1/2, 10^k], 20]` takes 0.1 s for k = 5 and 1.8 s for k = 6. After that:

* k = 8 with a limit of 8 s: `TimeConstrained` returned after 44 s.
* k = 30 with a limit of 5 s, and with `MemoryConstrained` at 300 MB: neither stopped it. The
  kernel grew past 4 GB in the first case, and we ended it by hand in both.
* k = 200 with a limit of 30 s: still running after more than two minutes, when we ended it.

A service that relies on these limits loses its kernel to one short input. The value itself is easy:
√(π/b) gives the 20 digits at once.

## The system contradicts itself

### 12. An order that goes in a circle {#f12}

Take a = 2⁵³ + 1, b = `N[2^53]` and c = 2⁵³ + 1/3. Then `Order[a, b]`, `Order[b, c]` and
`Order[c, a]` are all 1: a comes before b, b before c, and c before a. `Sort` returns three
different lists for three arrangements of these numbers, and `Union[{a, b, c}] === Union[{b, c, a}]`
is `False`.

### 13. An answer that depends on an earlier call {#f13}

```
r = NDSolveValue[{y'[t] == -y[t], y[0] == 1}, y, {t, 0, 1}, WorkingPrecision -> 30];
r[0.5]                       0.6065306595460613
r[1/3]; r[N[1/2, 30]];
r[0.5]                       0.60653065954606125400854802108...
```

The first call returns a machine number. After two calls with exact and high-precision arguments the
same call returns a number with 29 digits. The values agree; the type of the result does not.

### 14. A covariance that depends on how it is asked for {#f14}

The process X<sub>t</sub> = ½ X<sub>t−1</sub> + e<sub>t</sub> with noise of variance 1 is
`ARProcess[{1/2}, 1]`. Its covariance at lag h is (4/3)·2<sup>−|h|</sup>, since each step halves it.
`CovarianceFunction` gives this for a list of lags and for a symbolic lag, but not for a single number:

| lag | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| `CovarianceFunction[p, {0, 4}]` | 4/3 | 2/3 | 1/3 | 1/6 | 1/12 |
| `CovarianceFunction[p, h]`, one number at a time | 4/3 | 7/6 | 7/12 | 5/12 | 7/48 |

`CorrelationFunction[p, 1]` is 7/8 in place of 1/2 for the same reason, and `ARMAProcess` is affected
too: `ARMAProcess[{1/2}, {1/3}, 1]` at lag 2 gives 31/27 alone and 35/54 in a list.

## How we checked

* **Fresh kernel.** Every input was run in a new kernel, so no result depends on an earlier one.
* **An independent right answer.** An exact formula, the same function at higher precision, the dense
  form of the same matrix, or another answer of the same system. We never used our own program as the
  proof.
* **Our own mistakes.** The audit began with a longer list from our notes. Three entries turned out to
  be our errors, one of them a bug in wlr, and several others did not reproduce. They are not here.

**What we did not check.** One version on one platform. We have not read the source code, which is
closed, so this page describes behaviour and only guesses at causes. Some of these defects may be
known to the developers already.

**Environment.** Wolfram Language 15.0.0 for Mac OS X ARM (64-bit), 26 May 2026; runs of
19 December 2026, number 14 of 26 December 2026.

**To repeat it.** `wolframscript -file findings.wls 3` runs one finding. Number 11 does not stop by
itself, so watch its memory.

This is the second audit of this kind. The first was [ANUPQ](/gap/), a package of the GAP system.

Wolfram Language and Mathematica are trademarks of Wolfram Research, Inc. We are not affiliated with
the company.
