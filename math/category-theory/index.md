---
title: "Category theory"
lang: en
ru: /ru/math/category-theory/
description: "Where to start with category theory and where to go next: sites, papers, books from easy to hard, courses and video lectures in English and Russian."
---

# Category theory

[Mathematics](/math/) · [Back to main page](/)

Category theory describes mathematics through the relations between objects
rather than through what the objects are made of: an object is known by the
arrows that go into it and out of it. Below are materials to learn it from, with
a note on whom each one suits.

The list follows Ilya Molotov's collection
[“Materials on category theory”](https://molotovilya.space/статьи-и-заметки/математика/теория-категорий/1.-основы/материалы-по-теории-категорий/)
(in Russian). It used to live at `molotovilya.github.io/public_notes` and has
moved to `molotovilya.space`. The same site carries
[his series of notes](https://molotovilya.space/статьи-и-заметки/математика/теория-категорий/):
the basics, internal constructions (monomorphisms and epimorphisms, pullbacks,
exponentials, the subobject classifier), external ones (functors, limits, the
Yoneda lemma, adjunctions) and applications, with a video,
[“What is a category?”](https://www.youtube.com/watch?v=feBlY3HasNo).

## Sites and blogs

* [Category Theory for Programmers](https://bartoszmilewski.com/2014/10/28/category-theory-for-programmers-the-preface/)
  by Bartosz Milewski — a book written as a series of blog posts, explained
  through programming. Some chapters are translated into Russian
  [on Habr](https://habr.com/ru/users/leshabirukov/articles/).
* [Math3ma](https://www.math3ma.com/categories/category-theory) — Tai-Danae
  Bradley's blog, with visual posts on functors, natural transformations and limits.
* Two introductions on Habr, in Russian:
  [category theory in JavaScript, the category of sets](https://habr.com/ru/companies/cit/articles/313254/)
  and [functors, applicatives and monads in pictures](https://habr.com/ru/articles/183150/).
* [nLab](https://ncatlab.org/nlab/show/category+theory) — a mathematical wiki:
  rigorous definitions and the connections between concepts. Very broad, and it
  may put a beginner off.

## Papers

The applied line, the theory of co-design:

* A. Censi. [A Mathematical Theory of Co-Design](https://arxiv.org/abs/1512.08055) (2015)
* A. Censi. [Uncertainty in Monotone Co-Design Problems](https://arxiv.org/abs/1609.03103) (2017)
* G. Zardini et al. [Towards a Co-Design Framework for Future Mobility Systems](https://arxiv.org/abs/1910.07714) (2019)

## Books

From easy to hard. A Russian translation is mentioned where one exists.

### Starting out

* E. Cheng. [The Joy of Abstraction](https://www.cambridge.org/core/books/joy-of-abstraction/00D9AFD3046A406CB85D1AFF5450E657).
  The gentlest introduction, illustrated, starting from the very basics. The
  opening is slow.
* B. Fong, D. Spivak. [Seven Sketches in Compositionality](https://arxiv.org/abs/1803.05316)
  (translated into Russian). Goes straight to fairly advanced constructions, but
  in an applied key. Good for someone who knows a little and has not seen what
  it is for.
* F. W. Lawvere, S. Schanuel. Conceptual Mathematics: A First Introduction to Categories.
  An introduction without formal mathematics, through examples and dialogues.
  The best place to begin.
* B. Milewski. [Category Theory for Programmers](https://github.com/hmemcpy/milewski-ctfp-pdf)
  (translated into Russian). Practical examples tied to code.
* R. Goldblatt. Topoi: The Categorial Analysis of Logic (translated into Russian).
  A good introduction to the basic constructions, up to the chapters on toposes
  and logic.
* T.-D. Bradley. [What is Applied Category Theory?](https://arxiv.org/abs/1809.05923)
  A short text on applications.

### Going further

* V. S. Krishnan. An Introduction to Category Theory.
* M. M. Fokkinga. A Gentle Introduction to Category Theory. A compact
  introduction leaning towards computer science.
* S. Awodey. Category Theory. The standard university textbook.
* E. Riehl. [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf).
* J. Adámek, H. Herrlich, G. Strecker. [Abstract and Concrete Categories: The Joy of Cats](http://katmat.math.uni-bremen.de/acc/).
* B. Coecke, A. Kissinger. Picturing Quantum Processes (translated into Russian).
  Mostly string diagrams and quantum computation, but it shows symmetric
  monoidal categories at work.
* N. A. Vavilov, A. Yu. Luzgarev. Lectures on category theory (in Russian).
  Lecture notes.
* M. Barr, C. Wells. Category Theory for Computing Science. A formal immersion
  for computer scientists.
* A. S. Gordienko. [Category theory](https://teach-in.ru/file/synopsis/pdf/category-theory-MKv1.pdf)
  (in Russian). Notes of the course at the Faculty of Mechanics and Mathematics,
  Moscow State University.

### Deeper

* S. Mac Lane. Categories for the Working Mathematician. The classic; it needs
  preparation.
* F. Borceux. Handbook of Categorical Algebra (three volumes). An encyclopaedic
  reference.
* G. M. Kelly. Basic Concepts of Enriched Category Theory. Enriched categories.
* P. Freyd. Abelian Categories.
* A. Yekutieli. A Course on Derived Categories. Derived categories and
  homological algebra.
* E. Riehl. Categorical Homotopy Theory. Homotopy theory in the language of
  categories.

## Gennady Chernyshev's translations

Gennady Chernyshev has translated into Russian about a dozen books and several dozen
papers on category theory and functional programming. The translations are pdf
files on his blog, open to comments under each post. Below is his whole
[list](<https://henrychern.wordpress.com/2021/10/20/переводы/>), each item with its original.

### Books

* [Seven Sketches in Compositionality: An Invitation to Applied Category Theory](https://arxiv.org/abs/1803.05316) — B. Fong, D. Spivak; [Russian translation](https://henrychern.wordpress.com/2019/02/06/fong-spivak-%d1%81%d0%b5%d0%bc%d1%8c-%d1%8d%d1%81%d0%ba%d0%b8%d0%b7%d0%be%d0%b2-%d0%bf%d0%be-%d0%ba%d0%be%d0%bc%d0%bf%d0%be%d0%b7%d0%b8%d1%86%d0%b8%d0%be%d0%bd%d0%bd%d0%be%d1%81%d1%82%d0%b8/)
* [Category Theory: A Programming Language-Oriented Introduction](https://www.irif.fr/~mellies/mpri/mpri-ens/articles/curien-category-theory.pdf) — P.-L. Curien; [Russian translation](https://henrychern.wordpress.com/2018/11/30/curien-%d0%b2%d0%b2%d0%b5%d0%b4%d0%b5%d0%bd%d0%b8%d0%b5-%d0%b2-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8e-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-%d0%be%d1%80%d0%b8%d0%b5%d0%bd%d1%82%d0%b8/)
* [Homotopy Type Theory: Univalent Foundations of Mathematics](https://homotopytypetheory.org/book/) — The Univalent Foundations Program; [Russian translation](https://henrychern.wordpress.com/2017/11/03/%d0%b3%d0%be%d0%bc%d0%be%d1%82%d0%be%d0%bf%d0%b8%d1%87%d0%b5%d1%81%d0%ba%d0%b0%d1%8f-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d1%82%d0%b8%d0%bf%d0%be%d0%b2/)
* [The Dao of Functional Programming](https://github.com/BartoszMilewski/Publications/) — B. Milewski; [Russian translation](https://henrychern.wordpress.com/2022/09/23/milewski-%d0%b4%d0%b0%d0%be-%d1%84%d1%83%d0%bd%d0%ba%d1%86%d0%b8%d0%be%d0%bd%d0%b0%d0%bb%d1%8c%d0%bd%d0%be%d0%b3%d0%be-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%80%d0%be%d0%b2%d0%b0/)
* Initial Algebras, Terminal Coalgebras, and the Theory of Fixed Points of Functors — J. Adámek, S. Milius, L. Moss; [Russian translation](https://henrychern.wordpress.com/2021/06/30/adamek-milius-moss-%d0%b8%d0%bd%d0%b8%d1%86%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d1%8b-%d1%82%d0%b5%d1%80%d0%bc%d0%b8%d0%bd%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b/)
* [Coend Calculus](https://arxiv.org/abs/1501.02503) — F. Loregian; [Russian translation](https://henrychern.wordpress.com/2021/08/29/loregian-%d0%b8%d1%81%d1%87%d0%b8%d1%81%d0%bb%d0%b5%d0%bd%d0%b8%d0%b5-%d0%ba%d0%be-%d0%ba%d0%be%d0%bd%d1%86%d0%be%d0%b2/)
* [Category Theory Lecture Notes](http://www.dcs.ed.ac.uk/home/dt/CT/) — D. Turi; [Russian translation](https://henrychern.wordpress.com/2017/10/15/%d0%bb%d0%b5%d0%ba%d1%86%d0%b8%d0%b8-%d0%bf%d0%be-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d0%b8-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-turi/)
* Mathematics: Form and Function — S. Mac Lane; [Russian translation](https://henrychern.wordpress.com/2026/06/22/maclane-%d0%bc%d0%b0%d1%82%d0%b5%d0%bc%d0%b0%d1%82%d0%b8%d0%ba%d0%b0-%d1%84%d0%be%d1%80%d0%bc%d0%b0-%d0%b8-%d1%84%d1%83%d0%bd%d0%ba%d1%86%d0%b8%d1%8f/)
* Sheaves in Geometry and Logic: A First Introduction to Topos Theory — S. Mac Lane, I. Moerdijk; [Russian translation](https://henrychern.wordpress.com/2024/10/27/maclane-moerdijk-%d0%bf%d1%83%d1%87%d0%ba%d0%b8-%d0%b2-%d0%b3%d0%b5%d0%be%d0%bc%d0%b5%d1%82%d1%80%d0%b8%d0%b8-%d0%b8-%d0%bb%d0%be%d0%b3%d0%b8%d0%ba%d0%b5-%d0%b2%d0%b2%d0%b5%d0%b4%d0%b5%d0%bd%d0%b8/)
* [Haskell 2010 Language Report](https://www.haskell.org/definition/haskell2010.pdf) — S. Marlow (ed.); [Russian translation](https://henrychern.wordpress.com/2019/03/29/marlow-%d1%81%d1%82%d0%b0%d0%bd%d0%b4%d0%b0%d1%80%d1%82-%d1%8f%d0%b7%d1%8b%d0%ba%d0%b0-haskell-2010/)
* [Category Theory for Programmers](https://github.com/hmemcpy/milewski-ctfp-pdf) — B. Milewski; [Russian translation](https://henrychern.wordpress.com/2022/09/15/%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-%d0%b4%d0%bb%d1%8f-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%81%d1%82%d0%be%d0%b2/)
* [Temporal Type Theory: A Topos-Theoretic Approach to Systems and Behavior](https://arxiv.org/abs/1710.10258) — P. Schultz, D. Spivak; [Russian translation](https://henrychern.wordpress.com/2024/07/08/schultz-spivak-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d1%82%d0%b5%d0%bc%d0%bf%d0%be%d1%80%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d1%85-%d1%82%d0%b8%d0%bf%d0%be%d0%b2/)

### Posts by Bartosz Milewski

Most of the translations come from Milewski's blog: profunctors and optics
(lenses), adjunctions, limits and Kan extensions, sheaves, all with examples in
Haskell.

* [Applicative Functors](https://bartoszmilewski.com/2017/02/06/applicative-functors/); [Russian translation](https://henrychern.wordpress.com/2024/01/17/milewski-%d0%b0%d0%bf%d0%bf%d0%bb%d0%b8%d0%ba%d0%b0%d1%82%d0%b8%d0%b2%d0%bd%d1%8b%d0%b5-%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b/)
* [Weighted Colimits](https://bartoszmilewski.com/2020/07/20/weighted-colimits/); [Russian translation](https://henrychern.wordpress.com/2020/08/22/milewski-%d0%b2%d0%b7%d0%b2%d0%b5%d1%88%d0%b5%d0%bd%d0%bd%d1%8b%d0%b5-%d0%ba%d0%be%d0%bf%d1%80%d0%b5%d0%b4%d0%b5%d0%bb%d1%8b/)
* [Defunctionalization and Freyd's Theorem](https://bartoszmilewski.com/2020/08/03/defunctionalization-and-freyds-theorem/); [Russian translation](https://henrychern.wordpress.com/2020/08/22/milewski-%d0%b4%d0%b5%d1%84%d1%83%d0%bd%d0%ba%d1%86%d0%b8%d0%be%d0%bd%d0%b0%d0%bb%d0%b8%d0%b7%d0%b0%d1%86%d0%b8%d1%8f-%d0%b8-%d1%82%d0%b5%d0%be%d1%80%d0%b5%d0%bc%d0%b0-%d1%84%d1%80%d0%b5%d0%b9%d0%b4/)
* [Dependent Optics](https://bartoszmilewski.com/2021/09/04/dependent-optics/); [Russian translation](https://henrychern.wordpress.com/2021/10/09/milewski-%d0%b7%d0%b0%d0%b2%d0%b8%d1%81%d0%b8%d0%bc%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0/)
* [Teaching Optics through Conspiracy Theories](https://bartoszmilewski.com/2022/04/05/teaching-optics-through-conspiracy-theories/); [Russian translation](https://henrychern.wordpress.com/2022/05/04/milewski-%d0%b8-%d1%82%d0%b0%d0%b9%d0%bd%d0%be%d0%b5-%d1%81%d1%82%d0%b0%d0%bd%d0%be%d0%b2%d0%b8%d1%82%d1%81%d1%8f-%d1%8f%d0%b2%d0%bd%d1%8b%d0%bc/)
* [Initial Algebra as Directed Colimit](https://bartoszmilewski.com/2020/04/09/initial-algebra-as-directed-colimit/); [Russian translation](https://henrychern.wordpress.com/2020/04/16/milewski-%d0%b8%d0%bd%d0%b8%d1%86%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d0%b0-%d0%ba%d0%b0%d0%ba-%d0%bd%d0%b0%d0%bf%d1%80%d0%b0%d0%b2%d0%bb%d0%b5%d0%bd%d0%bd/)
* [Legalizing Comonad Composition](https://bartoszmilewski.com/2025/01/04/legalizing-comonad-composition/); [Russian translation](https://henrychern.wordpress.com/2025/01/06/milewski-%d0%bb%d0%b5%d0%b3%d0%b0%d0%bb%d0%b8%d0%b7%d0%b0%d1%86%d0%b8%d1%8f-%d0%ba%d0%be%d0%bc%d0%bf%d0%be%d0%b7%d0%b8%d1%86%d0%b8%d0%b8-%d0%ba%d0%be-%d0%bc%d0%be%d0%bd%d0%b0%d0%b4/)
* [Linear Lenses in Haskell](https://bartoszmilewski.com/2024/02/07/linear-lenses-in-haskell/); [Russian translation](https://henrychern.wordpress.com/2024/02/19/milewski-%d0%bb%d0%b8%d0%bd%d0%b5%d0%b9%d0%bd%d1%8b%d0%b5-%d0%bb%d0%b8%d0%bd%d0%b7%d1%8b-%d0%b2-haskell/)
* [Math is Your Insurance Policy](https://bartoszmilewski.com/2020/02/24/math-is-your-insurance-policy/); [Russian translation](https://henrychern.wordpress.com/2020/03/04/milevski-%d0%bc%d0%b0%d1%82%d0%b5%d0%bc%d0%b0%d1%82%d0%b8%d0%ba%d0%b0-%d1%8d%d1%82%d0%be-%d0%b2%d0%b0%d1%88-%d1%81%d1%82%d1%80%d0%b0%d1%85%d0%be%d0%b2%d0%be%d0%b9-%d0%bf%d0%be%d0%bb%d0%b8%d1%81/)
* [Monoidal Catamorphisms](https://bartoszmilewski.com/2020/06/15/monoidal-catamorphisms/); [Russian translation](https://henrychern.wordpress.com/2020/08/22/milewski-%d0%bc%d0%be%d0%bd%d0%be%d0%b8%d0%b4%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d0%ba%d0%b0%d1%82%d0%b0%d0%bc%d0%be%d1%80%d1%84%d0%b8%d0%b7%d0%bc%d1%8b/)
* [The Power of Adjunctions](https://bartoszmilewski.com/2019/09/20/the-power-of-adjunctions/); [Russian translation](https://henrychern.wordpress.com/2019/12/18/milewski-%d0%bc%d0%be%d1%89%d1%8c-%d1%81%d0%be%d0%bf%d1%80%d1%8f%d0%b6%d0%b5%d0%bd%d0%b8%d0%b9/)
* [Neural Networks, Pre-lenses, and Triple Tambara Modules](https://bartoszmilewski.com/2024/03/22/neural-networks-pre-lenses-and-triple-tambara-modules/); [Russian translation](https://henrychern.wordpress.com/2024/03/26/milewski-%d0%bd%d0%b5%d0%b9%d1%80%d0%be%d0%bd%d0%bd%d1%8b%d0%b5-%d1%81%d0%b5%d1%82%d0%b8-%d0%bf%d1%80%d0%b5%d0%b4-%d0%bb%d0%b8%d0%bd%d0%b7%d1%8b-%d0%b8-%d1%82%d1%80%d0%be%d0%b9%d0%bd%d1%8b%d0%b5/)
* [Fixed Points and Diagonal Arguments](https://bartoszmilewski.com/2019/11/06/fixed-points-and-diagonal-arguments/); [Russian translation](https://henrychern.wordpress.com/2019/12/23/milewski/)
* [Optics for the Working Mathematician](https://bartoszmilewski.com/2021/09/08/optics-for-the-working-mathematician/); [Russian translation](https://henrychern.wordpress.com/2021/10/07/milewski-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%b4%d0%bb%d1%8f-%d1%80%d0%b0%d0%b1%d0%be%d1%82%d0%b0%d1%8e%d1%89%d0%b5%d0%b3%d0%be-%d0%bc%d0%b0%d1%82%d0%b5%d0%bc%d0%b0%d1%82%d0%b8%d0%ba%d0%b0/)
* [Co-Presheaf Optics](https://bartoszmilewski.com/2021/12/28/co-presheaf-optics/); [Russian translation](https://henrychern.wordpress.com/2022/03/30/milewski-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%bd%d0%b0-%d0%ba%d0%be-%d0%bf%d1%80%d0%b5%d0%b4%d0%bf%d1%83%d1%87%d0%ba%d0%b0%d1%85/)
* [PolyLens](https://bartoszmilewski.com/2021/12/07/polylens/); [Russian translation](https://henrychern.wordpress.com/2022/03/30/milewski-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd%d0%be%d0%bc%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%bb%d0%b8%d0%bd%d0%b7%d0%b0/)
* [Pointwise Kan Extensions](https://bartoszmilewski.com/2018/01/23/pointwise-kan-extensions/); [Russian translation](https://henrychern.wordpress.com/2018/08/30/milewski-%d0%bf%d0%be%d1%82%d0%be%d1%87%d0%b5%d1%87%d0%bd%d1%8b%d0%b5-%d1%80%d0%b0%d1%81%d1%88%d0%b8%d1%80%d0%b5%d0%bd%d0%b8%d1%8f-%d0%ba%d0%b0%d0%bd%d0%b0/)
* [Presheaves and Topology, Sheaves and Topology, Coverages and Sites and three more posts](https://bartoszmilewski.com/2024/08/07/presheaves-and-topology/); [Russian translation](https://henrychern.wordpress.com/2024/10/08/milewski-%d0%bf%d1%80%d0%b5%d0%b4%d0%bf%d1%83%d1%87%d0%ba%d0%b8-%d0%bf%d1%83%d1%87%d0%ba%d0%b8-%d0%bf%d0%be%d0%ba%d1%80%d1%8b%d1%82%d0%b8%d1%8f-%d1%81%d0%b0%d0%b9%d1%82%d1%8b-%d0%b8-%d1%82%d0%be/)
* [Programming with Universal Constructions](https://bartoszmilewski.com/2019/07/03/programming-with-universal-constructions/); [Russian translation](https://henrychern.wordpress.com/2019/12/09/milewski-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%80%d0%be%d0%b2%d0%b0%d0%bd%d0%b8%d0%b5-%d1%81-%d0%b8%d1%81%d0%bf%d0%be%d0%bb%d1%8c%d0%b7%d0%be%d0%b2%d0%b0%d0%bd%d0%b8%d0%b5%d0%bc/)
* [Promonads, Arrows, and Einstein Notation for Profunctors](https://bartoszmilewski.com/2019/03/27/promonads-arrows-and-einstein-notation-for-profunctors/); [Russian translation](https://henrychern.wordpress.com/2019/11/14/milewski-%d0%bf%d1%80%d0%be%d0%bc%d0%be%d0%bd%d0%b0%d0%b4%d1%8b-%d1%81%d1%82%d1%80%d0%b5%d0%bb%d0%ba%d0%b8-%d0%b8-%d0%bd%d0%be%d1%82%d0%b0%d1%86%d0%b8%d1%8f-%d1%8d%d0%b9%d0%bd%d1%88%d1%82%d0%b5/)
* [Profunctor Optics: The Categorical View](https://bartoszmilewski.com/2017/07/07/profunctor-optics-the-categorical-view/); [Russian translation](https://henrychern.wordpress.com/2018/11/02/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0/)
* [Profunctor Equipment and the posts that follow it](https://bartoszmilewski.com/2026/04/24/profunctor-equipment/); [Russian translation](https://henrychern.wordpress.com/2026/05/01/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%be%d0%b5-%d0%be%d1%81%d0%bd%d0%b0%d1%89%d0%b5%d0%bd%d0%b8%d0%b5/)
* [Profunctor Representation of a Polynomial Lens](https://bartoszmilewski.com/2021/12/10/profunctor-representation-of-a-polynomial-lens/); [Russian translation](https://henrychern.wordpress.com/2022/03/30/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%be%d0%b5-%d0%bf%d1%80%d0%b5%d0%b4%d1%81%d1%82%d0%b0%d0%b2%d0%bb%d0%b5%d0%bd%d0%b8%d0%b5-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd/)
* [Profunctor Polymorphism](https://bartoszmilewski.com/2016/08/16/profunctor-polymorphism/); [Russian translation](https://henrychern.wordpress.com/2018/11/02/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d1%8b%d0%b9-%d0%bf%d0%be%d0%bb%d0%b8%d0%bc%d0%be%d1%80%d1%84%d0%b8%d0%b7%d0%bc/)
* [Profunctors as Relations](https://bartoszmilewski.com/2016/07/25/profunctors-as-relations/); [Russian translation](https://henrychern.wordpress.com/2018/11/02/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b-%d0%ba%d0%b0%d0%ba-%d0%be%d1%82%d0%bd%d0%be%d1%88%d0%b5%d0%bd%d0%b8%d1%8f/)
* [Fibrations, Cleavages and Lenses](https://bartoszmilewski.com/2019/10/09/fibrations-cleavages-and-lenses/); [Russian translation](https://henrychern.wordpress.com/2019/12/19/milewski-%d1%80%d0%b0%d1%81%d1%81%d0%bb%d0%be%d0%b5%d0%bd%d0%b8%d1%8f-%d1%80%d0%b0%d1%81%d1%89%d0%b5%d0%bf%d0%bb%d0%b5%d0%bd%d0%b8%d1%8f-%d0%b8-%d0%bb%d0%b8%d0%bd%d0%b7%d1%8b/)
* [Free Monoidal Functors; Free Monoidal Profunctors](https://bartoszmilewski.com/2018/02/17/free-monoidal-functors/); [Russian translation](https://henrychern.wordpress.com/2019/05/27/milewski-%d1%81%d0%b2%d0%be%d0%b1%d0%be%d0%b4%d0%bd%d1%8b%d0%b5-%d0%bc%d0%be%d0%bd%d0%be%d0%b8%d0%b4%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b/)
* [Free Monoid from Free Algebra, parts 1 and 2](https://bartoszmilewski.com/2018/07/30/free-monoid-from-free-algebra-part-1/); [Russian translation](https://henrychern.wordpress.com/2018/11/12/milewski-%d1%81%d0%b2%d0%be%d0%b1%d0%be%d0%b4%d0%bd%d1%8b%d0%b9-%d0%bc%d0%be%d0%bd%d0%be%d0%b8%d0%b4-%d0%b8%d0%b7-%d1%81%d0%b2%d0%be%d0%b1%d0%be%d0%b4%d0%bd%d0%be%d0%b9-%d0%b0%d0%bb%d0%b3%d0%b5/)
* [Freyd's Adjoint Functor Theorem](https://bartoszmilewski.com/2020/07/22/freyds-adjoint-functor-theorem/); [Russian translation](https://henrychern.wordpress.com/2020/08/22/milewski-%d1%82%d0%b5%d0%be%d1%80%d0%b5%d0%bc%d0%b0-%d1%84%d1%80%d0%b5%d0%b9%d0%b4%d0%b0-%d0%be-%d1%81%d0%be%d0%bf%d1%80%d1%8f%d0%b6%d0%b5%d0%bd%d0%bd%d0%be%d0%bc-%d1%84%d1%83%d0%bd%d0%ba%d1%82/)
* [Identity Types; Modeling Identity Types](https://bartoszmilewski.com/2025/09/22/identity-types/); [Russian translation](https://henrychern.wordpress.com/2025/10/28/milewski-%d1%82%d0%b8%d0%bf%d1%8b-%d1%82%d0%be%d0%b6%d0%b4%d0%b5%d1%81%d1%82%d0%b2%d0%b5%d0%bd%d0%bd%d0%be%d1%81%d1%82%d0%b5%d0%b9-%d0%b8-%d0%b8%d1%85-%d0%bc%d0%be%d0%b4%d0%b5%d0%bb%d0%b8%d1%80/)
* [Traversal Optics and Polynomial Functors](https://github.com/BartoszMilewski/Publications/blob/master/Traversals.pdf); [Russian translation](https://henrychern.wordpress.com/2021/04/20/milewski-%d1%82%d1%80%d0%b0%d0%b2%d0%b5%d1%80%d1%81%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%b8-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd%d0%be%d0%bc%d0%b8%d0%b0%d0%bb%d1%8c/)
* [Exercise in Coherence](https://bartoszmilewski.com/2023/09/19/exercise-in-coherence/); [Russian translation](https://henrychern.wordpress.com/2024/01/12/milewski-%d1%83%d0%bf%d1%80%d0%b0%d0%b6%d0%bd%d0%b5%d0%bd%d0%b8%d0%b5-%d0%bd%d0%b0-%d0%ba%d0%be%d0%b3%d0%b5%d1%80%d0%b5%d0%bd%d1%82%d0%bd%d0%be%d1%81%d1%82%d1%8c/)
* [Filtered Colimits](https://bartoszmilewski.com/2019/07/04/filtered-colimits/); [Russian translation](https://henrychern.wordpress.com/2019/12/10/__trashed/)

### Papers by other authors

* [Algebraic Databases](https://arxiv.org/abs/1602.03501) — P. Schultz, D. Spivak, C. Vasilakopoulou, R. Wisnesky; [Russian translation](https://henrychern.wordpress.com/2018/08/16/spivak-%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d0%b0%d0%b8%d1%87%d0%b5%d1%81%d0%ba%d0%b8%d0%b5-%d0%b1%d0%b0%d0%b7%d1%8b-%d0%b4%d0%b0%d0%bd%d0%bd%d1%8b%d1%85/)
* [Applicative Programming with Effects](http://strictlypositive.org/IdiomLite.pdf) — C. McBride, R. Paterson; [Russian translation](https://henrychern.wordpress.com/2020/02/06/mcbridge-paterson-%d0%b0%d0%bf%d0%bf%d0%bb%d0%b8%d0%ba%d0%b0%d1%82%d0%b8%d0%b2%d0%bd%d0%be%d0%b5-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%80%d0%be%d0%b2%d0%b0%d0%bd%d0%b8%d0%b5/)
* [Theorems for Free!](https://people.mpi-sws.org/~dreyer/tor/papers/wadler.pdf) — P. Wadler; [Russian translation](https://henrychern.wordpress.com/2017/11/22/freetrm-%d0%b1%d0%b5%d1%81%d0%bf%d0%bb%d0%b0%d1%82%d0%bd%d1%8b%d0%b5-%d1%82%d0%b5%d0%be%d1%80%d0%b5%d0%bc%d1%8b/)
* [Polynomial Functors and Trees](https://arxiv.org/abs/0807.2874) — J. Kock; [Russian translation](https://henrychern.wordpress.com/2026/08/25/kock-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd%d0%be%d0%bc%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b-%d0%b8-%d0%b4%d0%b5%d1%80%d0%b5%d0%b2%d1%8c%d1%8f/)
* [Profunctor Optics, a Categorical Update](https://arxiv.org/abs/2001.07488) — B. Clarke, D. Elkins, J. Gibbons, F. Loregian, B. Milewski, E. Pillmore, M. Román; [Russian translation](https://henrychern.wordpress.com/2022/03/28/%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%b0%d0%ba%d1%82/)
* [Profunctor Optics: Modular Data Accessors](https://arxiv.org/abs/1703.10857) — M. Pickering, J. Gibbons, N. Wu; [Russian translation](https://henrychern.wordpress.com/2020/02/17/gibbons-pickering-wu-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%bc%d0%be%d0%b4%d1%83%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5/)
* [An Elementary Illustrated Introduction to Simplicial Sets](https://arxiv.org/abs/0809.4221) — G. Friedman; [Russian translation](https://henrychern.wordpress.com/2026/08/17/friedman-%d1%81%d0%b8%d0%bc%d0%bf%d0%bb%d0%b8%d1%86%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d0%be%d0%b1%d1%8a%d0%b5%d0%ba%d1%82%d1%8b-%d0%b2-%d0%b8%d0%bb%d0%bb%d1%8e%d1%81%d1%82%d1%80%d0%b0%d1%86/)
* [Category Theory Using String Diagrams](https://arxiv.org/abs/1401.7220) — D. Marsden; [Russian translation](https://henrychern.wordpress.com/2018/10/30/marsden-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-%d0%b2-%d0%be%d0%b1%d0%be%d0%b7%d0%bd%d0%b0%d1%87%d0%b5%d0%bd%d0%b8%d1%8f%d1%85-%d1%81%d1%82%d1%80/)
* [Topology and Higher-Dimensional Category Theory: the Rough Idea](https://arxiv.org/abs/math/0106240) — T. Leinster; [Russian translation](https://henrychern.wordpress.com/2019/01/04/leinster-%d1%82%d0%be%d0%bf%d0%be%d0%bb%d0%be%d0%b3%d0%b8%d1%8f-%d0%b8-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d0%b2%d1%8b%d1%81%d1%88%d0%b8%d1%85-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8/)
* [Universal Coalgebra: A Theory of Systems](https://www.sciencedirect.com/science/article/pii/S0304397500000566) — J. J. M. M. Rutten; [Russian translation](https://henrychern.wordpress.com/2018/01/08/rutten-%d1%83%d0%bd%d0%b8%d0%b2%d0%b5%d1%80%d1%81%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%ba%d0%be%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d0%b0-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d1%81%d0%b8%d1%81/)

## Courses and video lectures

In English:

* [Category Theory for Programmers](https://www.youtube.com/playlist?list=PLbgaMIhjbmEnaH_LTkxLI7FMa2HsnawM_)
  (Bartosz Milewski). The video course to the book, about thirty lectures.
* [Category Theory Foundations](https://www.youtube.com/playlist?list=PLGCr8P_YncjVjwAxrifKgcQYtbZ3zuPlb)
  (Steve Awodey). A systematic course with proofs.
* [@CategoryTheoryProofs](https://www.youtube.com/@CategoryTheoryProofs/videos)
  — a channel covering a wide range of topics.
* [Applied Category Theory](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/)
  (MIT, David Spivak and Brendan Fong) — the course built on Seven Sketches.
* [Applied Category Theory](https://forum.azimuthproject.org/categories/applied-category-theory-course)
  (John Baez, Azimuth forum) — another course in applied category theory.

In Russian:

* [Category theory](https://www.youtube.com/playlist?list=PL_5UUSbdLWdQe-gbNt-DFgzGUbS3pRnh4)
  (Vitaly Bragilevsky). A special course for junior students: informal, with
  simple examples.
* [Category theory](https://www.youtube.com/playlist?list=PLcsjsqLLSfNDCuWtrjj6M7VucQjD-VVv4)
  (Alexei Gordienko, Moscow State University). A regular academic course,
  formal and systematic; the notes above go with it.
