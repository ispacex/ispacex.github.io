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
  (`tm /rv`, MATH-807) records which agent asked for each run (`claude-code` and
  `kimi` detected automatically, any other agent via `WLR_REMOTE_AGENT`) and lets
  us stop a runaway run.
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
| **Fast big integers** (MATH-766, MR !404) | `dashu-int` backend for `wl-core` (Karatsuba / Toom-Cook / NTT multiplication, Burnikel–Ziegler division, Lehmer GCD), divide-and-conquer radix conversion for `IntegerDigits` / `IntegerString` / `IntegerLength`, product-tree `Binomial` | `Mod[100000!, p]`: 16.8 s → **41 ms** native (**409×**), 64.9 s → **206 ms** WASM (**316×**); `IntegerLength[2^10^7]`: >120 s → **101 ms**; `IntegerLength[Fibonacci[10^6]]`: **454×** native / **471×** WASM | 1,100+ tests, KnotTheory 5,124/5,124, WASM suites green |
| **Security and adversarial inputs** (MATH-781, MR !404) | Shared 87-case adversarial suite (`adversarial.jsonl`) enforced in CI natively and in WASM; fixes for exponential DAG walks (`SameQ`, `Subst`, `Depth`), parser quadratic/exponential backtracking, missing deadline polling, NTT scratch allocation overflow, printer memory caps, and top-level `TerminatedEvaluation` | Inputs that used to hang for >20 s or trap the WASM worker now stop cleanly in ~0.1–0.7 s with a Mathematica-style message and keep the session alive | 1,100+ native tests, 91 WASM checks, KnotTheory 5,124/5,124 |
| **Real algebraic geometry** (MATH-719, MR !423) | Cylindrical algebraic decomposition (`Reduce`) for three or more real variables: exact Bareiss resultants and discriminants, sample-point lifting with symbolic `Root` objects; `Solve` with inequalities returning `ConditionalExpression`; `FindInstance` | `Reduce[x^2 + y^2 + z^2 < 1, {x, y, z}]` and mixed real/complex systems now reduce to Mathematica's nested `Inequality[...]` form | 1,178/1,178 tests; 6 review findings plus a residual-tolerance soundness bug fixed |
| **Conic optimization and multi-agent control** (MATH-636, MR !431) | Primal–dual Mehrotra interior-point solver (`LinearOptimization`, `ConicOptimization`, `SemidefiniteOptimization` over non-negative, second-order and semidefinite cones, sparse clique-tree KKT) and all 62 public symbols of CellularSheaves.jl's `ControlSheaves` (quadrotor LQR/DARE, MPC, layered escort) | 10×10 LMI (20 variables): **5.5 ms**; cached planar-quadrotor MPC: **70 ms**; 22-agent, 10-step layered escort simulation: **109 ms** | 1,234/1,234 tests; 114 cross-check rows against CellularSheaves.jl in Julia |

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
  whole notebook runs in **~0.1–0.25 s** in WebAssembly. The same cells were run in
  `wolframscript` (Mathematica 15.0.0): on <i>t</i> ∈ [0, 10] the total mechanical
  energy is conserved to within **9.9 × 10<sup>−6</sup>** in `wlr` and
  **4.5 × 10<sup>−5</sup>** in Mathematica (initial energy 9.614453), while the
  tip position at <i>t</i> = 10 differs by ≈ 5 × 10<sup>−4</sup> — the expected
  sensitive dependence of a chaotic trajectory on the adaptive solver's step
  sequence, not an error in the equations.
- **A bug our review caught:** in Kimi's first draft, cell 5 split the energy
  formula across three lines without enclosing parentheses, starting continuation
  lines with `+` and `-`. Wolfram Language ended the definition at the first
  newline, so potential energy was silently dropped and the reported `130.5` was
  the maximum of kinetic energy, not energy drift. Pre-merge diff review caught
  the extra intermediate output and missing potential energy; one pair of
  parentheses fixed it. The prompt, raw output and verification protocol are in
  [`docs/kimi-pendulum.md`](https://gitlab.com/ispacex/wlr/-/blob/main/docs/kimi-pendulum.md).

## Where Kimi helped on the mathematics behind wlr

The same models are used on our research mathematics: on the
[D₅ problem](/d5/), Kimi K3.1 Pro proved the monomial bound M′ that closes the
three-generator case for cyclic γ<sub>4</sub> ≅ C<sub>3<sup>k</sup></sub> of any
exponent ([d5: AI in the project](/d5/ai.html)), and wrote the four main proof
blocks of a ~3,600-line Lean 4 formalization
([group-dimension#48](https://github.com/ispacex/group-dimension/pull/48)).
Kimi Code also serves as an independent adversarial reviewer (checklist 703):
on M′ it caught a subtle indexing slip in the paper draft before merge.
