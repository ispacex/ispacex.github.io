---
title: "Research tools"
lang: en
ru: /ru/math/tools/
description: "Open tools we build for our computations: wlr, a Wolfram Language interpreter in Rust; ocwl, a core in OCaml; an Elm to WebAssembly compiler; the ANUPQ audit."
---

# Research tools

[Mathematics](/math/) · [Back to main page](/)

Software we write for our own computations and publish openly.

## Wolfram Language

* **[wlr](/math/tools/wlr/)** (*in development*; [repository](https://gitlab.com/ispacex/wlr),
  [browser notebook](https://wl-notebook.vercel.app)): a Wolfram Language
  interpreter in Rust. It runs as a command-line program, as a Python module, and as
  WebAssembly in a browser notebook. The aim is to give the same answers as
  Mathematica 15 on real packages, among them N. Strickland's package on the homotopy
  groups of spheres, KnotTheory and Combinatorica. It also carries ports of Catlab.jl,
  AlgebraicPetri.jl and CellularSheaves.jl. Licence: MIT or Apache-2.0.
  Built with AI coding agents; see [wlr and Kimi](/math/tools/wlr/) for four kernel
  tasks implemented by Kimi Code and a browser simulation written by Kimi K3.1 Pro.
* **[ocwl](https://gitlab.com/ispacex/ocwl)** (*experimental*): a second, independent
  Wolfram Language core, written in OCaml 5 to a common specification, with native and
  WebAssembly builds. Both cores are checked against one conformance suite. For now a
  spike that measures what such a core costs. Licence: MIT or Apache-2.0.

## Compilers

* **elm-wasm** (*planned*): an unofficial backend for the Elm compiler that emits
  WebAssembly (WasmGC) in place of JavaScript. It is not affiliated with the Elm project.

## Audits

* [Wolfram Language 15: a correctness audit](/math/wolfram/): thirteen defects found while
  checking wlr against Mathematica, each with a reproducer and an independent right answer.
* [ANUPQ: a correctness audit](/gap/): the GAP package for p-groups that the D₅
  computations rely on. It has nine defects, each with a reproducer, and the fixes
  proposed upstream.
