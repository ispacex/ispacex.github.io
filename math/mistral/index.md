---
title: "Mistral models on research mathematics: three case studies"
lang: en
ru: /ru/math/mistral/
description: "Mistral OCR and Mistral Large 4 read a table of homotopy groups from a 2003 scan; Mistral Medium 3.5 (also served as Magistral Medium) tries three lemmas of a Lean formalization and adds two builtins to a Wolfram Language interpreter. Every result checked against an independent reference; failures included."
---

# Mistral models on research mathematics: three case studies

[Mathematics](/math/) · [Research tools](/math/tools/) · [Back to main page](/)

*December 2026.* We took three tasks from our own work and gave each to a Mistral model
through the API. Each answer was checked by something that does not depend on the model:
a verified transcription, a Lean build, a test suite. Failures are reported along with the
successes, with the setup, the number of attempts and the cost. The scripts, prompts and
the raw API responses (all but one aborted early call) are in the public repository
**[ispacex/mistral-math-cases](https://github.com/ispacex/mistral-math-cases)**.

| case | task | model | result |
|---|---|---|---|
| [1](#case-1-reading-a-table-of-homotopy-groups-from-a-scan) | read the tables of Toda (2003) from the scan | `mistral-ocr-latest`, `mistral-large-4` | vision: **80–83 %** of the non-zero cells of §5.6 right in each run (one run only after undoing format slips), under a third of the rows exact; OCR → text: 43 %; §6.5 largely lost to API errors |
| [2](#case-2-two-missing-builtins-for-wlr) | implement two missing builtins of our Wolfram Language interpreter | `mistral-medium-3-5` | `ExtendedGCD` passes every check at attempt 3 ([merge request](https://gitlab.com/ispacex/wlr/-/merge_requests/1)); `Residue` stops at 13 of 15 checks (residues at infinity) after 6 attempts |
| [3](#case-3-three-lemmas-of-a-lean-formalization) | prove three lemmas of our Lean formalization | `magistral-medium-latest` (= Mistral Medium 3.5) | **0 of 3** lemmas proved, 8 attempts each |

All Mistral API calls of this page (discarded runs included): 83 calls, 1.98 M input and 1.27 M output tokens, **$9.15** (magistral-medium-latest $6.33, mistral-large-4 $0.83, mistral-medium-3-5 $1.97, mistral-ocr-latest $0.02). Costs are at Mistral's list prices on 10 December 2026, with one estimate: Mistral
Medium 3.5 has no line of its own on the pricing page, and we count it at the Magistral Medium
rate ($2 / $5 per million input / output tokens), so $8.31 of the total is an upper estimate.
One early OCR call, stopped by us after about 12 minutes, is neither logged nor counted.

**One model, two names.** Case 3 called `magistral-medium-latest`, case 2 `mistral-medium-3-5`;
on 10 December the API lists both as aliases of the same model, Mistral Medium 3.5. Cases 2 and 3
are therefore the same model on two kinds of task.

## Case 1: reading a table of homotopy groups from a scan

**Task.** H. Toda's *Unstable 3-primary homotopy groups of spheres* (Econoinformatics 29, 2003)
ends with two tables of the groups π<sub>n+k</sub>(S<sup>n</sup>) at the prime 3: §5.6 for
k ≤ 55 and §6.5 for 56 ≤ k ≤ 79, odd n up to 29 and 37. They are not printed as numbers but as
diagrams: a dot is Z/3, a circle Z/9, a triangle Z/27, and dots in neighbouring columns are joined by
`=` or arrows, so that which sphere a dot belongs to is given only by its horizontal position.
The only copy online is a scan with an OCR text layer that does not contain the tables. We read
the tables by eye earlier this year and checked our transcription against Toda's 1962 tables,
Ravenel's tables and the Adams E<sub>2</sub> term; it is published as
[toda2003.html](/metalibrary/toda2003.html) (1,202 cells).

**Setup.** The four table pages (PDF pages 67, 68, 80, 81 of
[the scan](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Toda03-ocr.pdf)),
two pipelines, the same target format (one line per printed row, each chain with its starting
column):

- **A.** `mistral-ocr-latest` on the page, then `mistral-large-4` (text only, reasoning effort
  medium) turns its Markdown into the target format;
- **B.** `mistral-large-4` with vision on a 150 dpi image of the page (reasoning effort low),
  three independent runs: run 1 at temperature 0, runs 2 and 3 at 0.3.

**How it was checked.** A script parses every answer, computes the group in every cell
(k, n) exactly as our site does, and compares it with our transcription. Most cells are 0, so the
honest number is the share of *non-zero* cells (non-zero in the reference or in the reading) that
came out right. Two slips of format (a row number written where `m` should be, column numbers
written inside a chain) are undone in the second column; the reading itself is not touched.

| section | pipeline | pages with no answer | non-zero cells right | same, format slips undone | printed rows exact (slips undone) |
|---|---|---:|---:|---:|---:|
| §5.6 | A (OCR -> large-4) | 1 of 2 | 211/492 (43 %) | 211/492 (43 %) | 19/78 (24 %) |
| §5.6 | B (large-4 vision) run 1 | 0 of 2 | 219/488 (45 %) | 408/492 (83 %) | 24/78 (31 %) |
| §5.6 | B (large-4 vision) run 2 | 0 of 2 | 415/498 (83 %) | 415/498 (83 %) | 21/78 (27 %) |
| §5.6 | B (large-4 vision) run 3 | 0 of 2 | 395/495 (80 %) | 395/495 (80 %) | 22/78 (28 %) |
| §6.5 | A (OCR -> large-4) | 1 of 2 | 0/258 (0 %) | 0/258 (0 %) | 0/48 (0 %) |
| §6.5 | B (large-4 vision) run 1 | 1 of 2 | 0/258 (0 %) | 44/262 (17 %) | 3/48 (6 %) |
| §6.5 | B (large-4 vision) run 2 | 1 of 2 | 6/259 (2 %) | 46/264 (17 %) | 2/48 (4 %) |
| §6.5 | B (large-4 vision) run 3 | 0 of 2 | 41/261 (16 %) | 215/271 (79 %) | 15/48 (31 %) |

API use for this case: 4 OCR pages and 32 calls of mistral-large-4 (15 streams ended with a server error, 4 spent the whole 32 000-token output on reasoning); 75 k input and 371 k output tokens, $0.85.

**What we see.**

- The OCR model alone cannot do it. On §5.6 its Markdown keeps the symbols and the order of
  each row but not the column positions, so only rows that start at S<sup>3</sup> come out right;
  for the second page of §5.6, Large 4 returned nothing (one stream error, one run out of
  output tokens).
  On the §6.5 pages the OCR returned only the section heading (page 80) or nothing (page 81).
- With vision, Large 4 gets **80–83 % of the non-zero cells** of §5.6 right in every run (run 1
  only after its format slips are undone). The
  typical error is a long chain of `=` with a dot too many or too few, or a short chain put one
  column off. Exactly reproduced rows stay below a third. That is a useful first draft, but not a
  transcription one can cite without checking every row.
- §6.5 (18 spheres, denser rows) is where it broke down for reasons other than reading: on
  page 80, 11 of the 12 vision requests ended with a server-side error in the middle of the stream, after 1,900–8,800 tokens of reasoning; two of the three runs got no answer for that page even with retries (page 81 lost 3 of 6 requests the same way). The one run that returned both pages got
  79 % of the non-zero cells right once its format slips were undone.
- Reasoning effort: the first call (default effort, pipeline A) and the first vision call
  (medium effort) each spent all 32,000 output tokens on reasoning and returned nothing; one more
  medium-effort vision call was aborted. Medium effort worked for pipeline A on pages 67 and 80 and
  failed on 68 and 81. We switched vision to low effort; its successful answers took 2–3 minutes,
  and up to 9 and 11 minutes for pages 81 and 80. Two calls are too few to call this a rule.

**Limitations.** One scan, four pages, three runs; no prompt tuning beyond the format
description; images at 150 dpi only.

## Case 2: two missing builtins for wlr

**Task.** [wlr](https://gitlab.com/ispacex/wlr) is our Wolfram Language interpreter in Rust.
Our coverage map ranks the functions it lacks; we took two: `ExtendedGCD` (number theory, absent)
and `Residue` (complex analysis, absent).

**Setup.** `mistral-medium-3-5` (Mistral Medium 3.5, which the API also serves as
`mistral-vibe-cli-latest` and `magistral-medium-latest`; reasoning effort high), at most 6
attempts per builtin. The prompt: a specification of the
function, about 28 KB of excerpts of the wlr source (the builtin table, an example builtin, the
public API of the expression and evaluator types), and a fixed answer format: a new Rust module,
its entry in the builtin table, and tests. Our harness inserts the module into a checkout of wlr
at `1de8d89`, builds it with `cargo build --release` on our runner, and runs a reference script
the model has not seen. Build errors or the failed reference cases go back to the model.

The loops reported below are the third try for each builtin; the first two were lost to errors
in our harness, not the model's (`runs/discarded/`, with a note on each): a parser that wanted
code fences; for `ExtendedGCD`, a missing step that every new name in the ``System` `` context needs (after which the
prompt says so); for `Residue`, a build reported as failed while it was still queued. One of these
discarded `Residue` runs went further than the reported one: 14 of 15 checks at its second
attempt (it also got `1/z^2` at infinity, which is 0).

**How it was checked.** The reference scripts are in the repository
([`ref_extended_gcd.wl`](https://github.com/ispacex/mistral-math-cases/blob/main/wlr/ref_extended_gcd.wl),
[`ref_residue.wl`](https://github.com/ispacex/mistral-math-cases/blob/main/wlr/ref_residue.wl)).
`ExtendedGCD`: the documented examples (as in the Mathics3 doctests, which follow the Wolfram
documentation) and, on 240 random inputs (30 pairs of them up to 10<sup>30</sup>) and a few edge cases, the Bezout identity, the GCD and
small coefficients (|r1| ≤ |n2|/g, |r2| ≤ |n1|/g). `Residue`: 15 residues computed by hand from Laurent expansions, compared up
to `Simplify`. A builtin that passed then went through wlr's whole test suite (`cargo test -p
wl-core`), compared with the same suite on the unmodified tree, and was then edited by hand where
the review asked for it.

| builtin | result | attempts | per attempt: build, then reference checks passed | tokens in / out | cost |
|---|---|---:|---|---|---:|
| `ExtendedGCD` | **passes** | 3 | no answer (output limit), build ✘, 14/14 | 31 k / 78 k | $0.45 |
| `Residue` | failed | 6 | build ✘, 13/15, build ✘, 13/15, 13/15, 13/15 | 85 k / 64 k | $0.49 |

**What we see.**

- `ExtendedGCD`: the first answer was 40,000 tokens of reasoning and no code, the second did not
  compile, the third passed all 14 reference checks. In wlr's whole test suite it caused one
  extra failure, the catalog check that every builtin has a usage line and a reference page, which
  were not part of the task; we added them by hand. Our review then asked for two edits to the
  model's code: an unused import (a warning, and wlr's CI treats warnings as errors) and a
  recursive Euclid that would overflow the stack on integers with about a million digits, now a
  loop. With these changes the whole suite (`cargo test -p wl-core`, warnings as errors) fails only
  one test, a reference example in `BeginPackage`, which fails on the unmodified tree too (there,
  a timing test of `NDSolve` failed as well); the reference coverage check passes. The code is in
  [merge request !1](https://gitlab.com/ispacex/wlr/-/merge_requests/1) of wlr, for review as
  any other contribution.
- `Residue`: from the second attempt on, every answer that compiled passed the 13 checks at finite
  points (simple and multiple poles, `Cot`, `1/Sin`, `Gamma` at −2, `Sin[z]/z^4`, a symbolic
  pole) and left the two residues at infinity unevaluated. Three rounds with exactly these two
  failures in the feedback (after attempts 2, 4 and 5) did not fix them.

**Limitations.** Two functions; both are small and well specified. Gaussian integers
(`ExtendedGCD[2 + I, 3]`) are out of scope. The model's own tests were not used as evidence:
their expected values come from the model itself.

## Case 3: three lemmas of a Lean formalization

**Task.** The same three lemmas on which we tested Leanstral in November (below), from our Lean 4
formalization of D₅ = 1 for groups with abelianization C₃ × C₉ × C₉
([group-dimension](https://github.com/ispacex/group-dimension), PR #48): the commutator identity
K3, [a, xⁿ] = [a, x]ⁿ [a, x, x]<sup>C(n,2)</sup> for a ∈ γ₂ in a group of class ≤ 4, and the two
exact identities `v_exact` and `w_exact` (about 170 and 220 lines of proof in our version).

**Setup.** `magistral-medium-latest` (an alias of Mistral Medium 3.5, see above; reasoning effort high, at most 48 000
output tokens), at most 8 attempts per lemma, as in the Leanstral run. The prompt: the statements
of all project declarations the file imports (about 125 KB, proofs omitted) and the whole file
with the lemma's proof replaced by `sorry`. The answer replaces the declaration; our runner
builds the module (`lake build`, Lean 4.35, Mathlib) at commit `9ec3a96` and the Lean errors go
back to the model. A pass needs a clean build, no `sorry`, the statement unchanged, and
`#print axioms` showing only `propext`, `Classical.choice`, `Quot.sound`. The build check was
tested both ways first: the original file passes, and the file with `sorry`, which builds, is
rejected for the `sorry` and for `sorryAx` among the axioms.

| lemma | result | attempts | builds | tokens in / out | cost |
|---|---|---:|---:|---|---:|
| K3 (`tc_pow_right_K3`) | failed | 8 | 8 | 0.52 M / 0.08 M | $1.44 |
| `v_exact` | failed | 8 | 4 | 0.53 M / 0.29 M | $2.49 |
| `w_exact` | failed | 8 | 4 | 0.57 M / 0.25 M | $2.40 |
| total | | | | 1.62 M / 0.62 M | $6.33 |

| what went wrong in an attempt (first error) | attempts |
|---|---:|
| output limit reached, no complete answer | 6 |
| `rw`: pattern not found | 5 |
| unknown identifier | 4 |
| typeclass problem stuck | 3 |
| type mismatch | 2 |
| no answer (reasoning only, empty reply) | 2 |
| `omega` failed | 1 |
| `simp` made no progress | 1 |

**What we see.** None of the three lemmas was proved. On the two long lemmas, half of the
attempts (4 of 8 each) ran into the output limit, or came back with reasoning only, and produced
no build; of the answers that did build, `v_exact` failed at unknown identifiers (3) and a type
mismatch (1), `w_exact` at a stuck typeclass problem (3) and a `simp` that made no progress (1).
K3 is a short induction (36 lines in our version); all 8 attempts there reached the build and
failed it, 5 of them at a `rw` whose pattern does not occur in the goal.

**Limitations.** No access to the repository and no `lean-lsp-mcp`: the model sees only the
statements and the build errors. Agents that can search the repository and run their own
builds do much better on this code (Kimi K3.1 Pro proved all three). The setup follows the November Leanstral run (same
lemmas, same loop, same number of attempts) but the context differs: Leanstral got about 132 KB of
excerpts and the paper proof, Magistral the statements of the imported declarations and the file,
without the paper proof. It is not the best way to use either model.

## Leanstral on the same lemmas (November 2026): what failed

On 12 November 2026 we gave the same three lemmas to **Leanstral 1.5.1**
(`labs-leanstral-1-5-1`, Mistral API, Labs) in the same loop: answer, `lake build` on our
runner, errors back, at most 8 attempts per lemma. The context was ~132 KB: excerpts of the
project files and the paper proof. The model had no access to the repository and no
`lean-lsp-mcp`.

| lemma | Leanstral 1.5.1 | GLM 5.3 (agent) | Kimi K3.1 Pro (agent) |
|---|---|---|---|
| K3 | failed: 8 attempts, 45 min, 0.68 M tokens (and 3 failed attempts before) | proved at the first build | proved (as part of `v_exact`) |
| `v_exact` | failed: 8 attempts, 26 min, 0.74 M tokens | failed (~3 h, 48 builds, with `w_exact`) | proved (82 builds, ~1 h 45 min, with `w_exact`) |
| `w_exact` | failed: 8 attempts, 25 min, 0.73 M tokens | failed | proved |
| total | **0 of 3**, ≈ 2.15 M tokens, ≈ 1.6 h, $0 (Labs was free) | 1 of 3 | 3 of 3 |

**Error types we saw** (from the notes of that run; the per-attempt transcripts were not
kept, so we cannot give counts per type):

1. **Empty answers.** The reasoning used up the output token limit and no Lean code came back.
   This was the most frequent failure.
2. **Syntax errors** in otherwise plausible proof scripts.
3. **`rw` failures**: the rewrite rule did not match the goal.
4. Our notes of that run say it **did not get close** to a proof of any of the three lemmas.

**The conditions were not equal.** Kimi and GLM worked as agents in a VM with `grep` over the
repository and their own builds; Leanstral got a fixed context and only the build errors. That
is how Mistral does *not* recommend running Leanstral (it recommends an agent with
`lean-lsp-mcp` and access to the project). The comparison says something about our workflow,
not about the model's ceiling.

**What has changed since.** Leanstral 1.5 and 1.5.1 were retired from the API (on our key
both ids answer `400 invalid_model` on 10 December 2026; the docs list them as retired with no
replacement). The open weights (`mistralai/Leanstral-1.5-119B-A6B`, Apache-2.0) remain. A
rerun under equal conditions (self-hosted Leanstral as an agent with `lean-lsp-mcp`, the same
three lemmas, the same budget) will follow when we have GPUs for it; this page will be updated
then.

## Reproducing

Everything is in [ispacex/mistral-math-cases](https://github.com/ispacex/mistral-math-cases):
`common/mistral.py` (the client; it logs every request and response), `ocr/`, `wlr/`, `lean/`
(the loops and the reference checks), `runs/` (all prompts, answers, build logs and
`calls.jsonl` with the full responses, reasoning included), and `report/make_tables.py`, which
computes the tables and totals on this page from `runs/` (`report/build_page.py` puts them into
the page). The Leanstral section comes from the notes of the November run, whose transcripts
were not kept. Runs lost to errors in our own harness are kept
in `runs/discarded/`, each with a note. Only public material was sent to Mistral.
