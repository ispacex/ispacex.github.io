---
title: "Mathematics"
lang: en
ru: /ru/math/
description: "The D₅ problem (Kourovka notebook, Problem 20.84), a recomputation of the coloured metalibrary, and a correctness audit of the GAP package ANUPQ."
---

# Mathematics

[Back to main page](/)

Mathematics we have come across in our work, and computations we have done
ourselves, and the software we rely on.

* [Coloured metalibraries](/math/libraries/) — R. Mikhailov's lecture
  “Coloured metalibraries. The mind of space” (2016) and our recomputation of it
* [Category theory](/math/category-theory/) — where to start and where to go next:
  sites, papers, books from easy to hard, courses and video lectures
* [The D₅ problem](/d5/) — is D₅(G) ⊆ γ₄(G) for every group
  (Kourovka notebook, Problem 20.84)? What is proved and what is computed, coverage maps, the paper draft

## Software

* [Research tools](/math/tools/) — [wlr](/math/tools/wlr/), a Wolfram Language interpreter in Rust
  built with AI agents and Kimi (in development), and the tools we plan to publish next
* [Mistral models on research mathematics](/math/mistral/) — three case studies: reading a table
  of homotopy groups from a scan, two builtins for wlr, three Lean lemmas; every result checked
  against an independent reference, failures included
* [ANUPQ: a correctness audit](/gap/) — the GAP package for p-groups
  (`PqDescendants`, `PqPCover`, `PqStandardPresentation`) that the D₅ computations rely on:
  nine defects with a reproducer each, the fixes proposed upstream, differential checks
  against the SmallGroups library, and the [items still open](/gap/open.html)
