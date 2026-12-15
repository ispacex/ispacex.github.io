---
title: "wlr: building an open Wolfram Language kernel with AI agents and Kimi"
lang: en
ru: /ru/math/tools/wlr/
description: "How we build wlr, an open-source Wolfram Language interpreter in Rust, with coding agents: four kernel tasks implemented by Kimi Code (big integers 409× faster, security suite, real CAD, conic optimization and control), and a simulation written by Kimi that runs in the browser."
---

# wlr: building an open Wolfram Language kernel with AI agents and Kimi

[Mathematics](/math/) · [Research tools](/math/tools/) · [Back to main page](/)

*December 2026.* **[wlr](https://gitlab.com/ispacex/wlr)** is our open-source
interpreter of the Wolfram Language, written in Rust (licence MIT or Apache-2.0).
It runs as a command-line program, as a Python module, as a cloud kernel, and as
WebAssembly in a browser notebook — [wl-notebook.vercel.app](https://wl-notebook.vercel.app) —
with no Mathematica licence needed to evaluate a notebook. Its reference is
Mathematica 15: on real packages such as N. Strickland's Toda package, KnotTheory,
Combinatorica and ports of Catlab.jl, AlgebraicPetri.jl and CellularSheaves.jl, the
answers must agree with Mathematica's.

Most of the code is written by AI coding agents working from issues, and every
change is checked by machinery that does not trust the model:

- **Remote verification** (`scripts/wlr-remote-verify.sh` on our `ax42` runner):
  `cargo fmt`, `clippy -D warnings`, over 1,200 Rust tests, and more than 3,100
  differential `eval_cases` rows compared against Mathematica 15. Our job tracker
  (`tm /rv`, MATH-807) records which agent asked for each run — `claude-code`,
  `kimi` (via `KIMI_CODE_SESSION_ID`) or `codex` — and lets us stop a runaway run.
- **Golden suites**: 5,124 KnotTheory checks, Combinatorica and Categorica fixtures,
  and cross-checks of ported Julia packages against the original Julia code.
- **WebAssembly parity**: the same conformance and adversarial suites run under
  Node against the `.wasm` module, and every example in the browser notebook is
  evaluated cell by cell in a fresh WASM session (`web/tests/examples.mjs`).
- **Independent review**: no merge goes in on the author's word alone. Several
  rounds of our checklist review (703) are carried out by a separate agent, including
  Kimi Code itself.

## Kernel tasks implemented by Kimi Code

Kimi Code (`kimi-for-coding`) worked as the implementation agent on four substantial
parts of the kernel in December 2026. Each was merged after green CI (18–20 jobs)
and full remote verification.

| task | what Kimi implemented | measured result | verification |
|---|---|---|---|
| **Fast big integers** (MATH-766, MR !404) | `dashu-int` backend for `wl-core` (Karatsuba / Toom-Cook / NTT multiplication, Burnikel–Ziegler division, Lehmer GCD), divide-and-conquer radix conversion for `IntegerDigits` / `IntegerString` / `IntegerLength`, product-tree `Binomial` | `Mod[100000!, p]`: 16.8 s → **41 ms** native (**409×**), 64.9 s → **206 ms** WASM (**316×**); `IntegerLength[2^10^7]`: >120 s → **101 ms**; `IntegerLength[Fibonacci[10^6]]`: **454×** native / **471×** WASM | 1,093 tests, KnotTheory 5,124/5,124, WASM suites green |
| **Security and adversarial inputs** (MATH-781, MR !404) | Shared 87-case adversarial suite (`adversarial.jsonl`) enforced in CI natively and in WASM; fixes for exponential DAG walks (`SameQ`, `Subst`, `Depth`), parser quadratic/exponential backtracking, missing deadline polling, NTT scratch allocation overflow, printer memory caps, and top-level `TerminatedEvaluation` | Inputs that used to hang for >20 s or trap the WASM worker now stop cleanly in ~0.1–0.7 s with a Mathematica-style message and keep the session alive | 1,093 native tests, 91 WASM checks, KnotTheory 5,124/5,124 |
| **Real algebraic geometry** (MATH-719, MR !423) | Cylindrical algebraic decomposition (`Reduce`) for three or more real variables: exact Bareiss resultants and discriminants, sample-point lifting with symbolic `Root` objects; `Solve` with inequalities returning `ConditionalExpression`; `FindInstance` | `Reduce[x^2 + y^2 + z^2 < 1, {x, y, z}]` and mixed real/complex systems now reduce to Mathematica's nested `Inequality[...]` form | 1,178/1,178 tests; 6 review findings plus a residual-tolerance soundness bug fixed |
| **Conic optimization and multi-agent control** (MATH-636, MR !431) | Primal–dual Mehrotra interior-point solver (`LinearOptimization`, `ConicOptimization`, `SemidefiniteOptimization` over non-negative, second-order and semidefinite cones, sparse clique-tree KKT) and all 62 public symbols of CellularSheaves.jl's `ControlSheaves` (quadrotor LQR/DARE, MPC, layered escort) | 10×10 LMI (20 variables): **5.5 ms**; cached planar-quadrotor MPC: **70 ms**; 22-agent layered escort step: **109 ms** | 1,234/1,234 tests; 114 cross-check rows against CellularSheaves.jl in Julia |

## A simulation written by Kimi, running in your browser

The other side of the workflow is using Kimi not on the Rust kernel, but *in* the
Wolfram Language itself: asking Kimi K3.1 Pro to write a simulation as ordinary
Wolfram Language cells, checking it against Mathematica 15 and the laws of physics,
and shipping it as a built-in notebook of [wl-notebook.vercel.app](https://wl-notebook.vercel.app).

- **Live notebook:** [Double pendulum, written by Kimi K3.1 Pro](https://wl-notebook.vercel.app/#kimi-pendulum)
  (choose *Examples → Double pendulum (Kimi)* in the notebook, or open the link —
  it loads the cells and runs them in WebAssembly).
- **What it does:** integrates the four first-order equations of a chaotic double
  pendulum with `NDSolve`, plots both angles and the tip's trajectory, checks the
  drift of total mechanical energy over the integration interval, and plays an
  81-frame animation of the pendulum with its traced path. Before writing a line of
  code, Kimi fetched `wlr`'s public `README.md`, `notebook.js` and `examples.js` to
  match the notebook's conventions; it produced all 8 cells in one pass.
- **How it was checked:** every cell is evaluated in a fresh WASM session by
  `web/tests/examples.mjs` (no messages, no `$Failed`, valid SVG graphics) — the
  whole notebook runs in **~0.1–0.26 s** in WebAssembly. The same cells were run in
  `wolframscript` (Mathematica 15.0.0): the maximum absolute energy drift on
  $t \in [0, 10]$ agrees (**130.5** in both, $130.50040347400616$ in Mathematica),
  while the tip position at $t = 10$ differs by $\approx 5 \times 10^{-4}$ — the
  expected sensitive dependence of a chaotic trajectory on the adaptive solver's
  step sequence, not an error in the equations.

## Where Kimi helped on the mathematics behind wlr

The same models are used on our research mathematics: on the
[D₅ problem](/d5/), Kimi K3.1 Pro proved the monomial bound M′ that closes the
three-generator case for cyclic $\gamma_4 \cong C_{3^k}$ of any exponent
([d5: AI in the project](/d5/ai.html)), and wrote three of the four proof blocks of
a 1,500-line Lean 4 formalization ([group-dimension#48](https://github.com/ispacex/group-dimension/pull/48)).
Kimi Code also serves as an independent adversarial reviewer (checklist 703):
on M′ it caught a subtle indexing slip in the paper draft before merge.
