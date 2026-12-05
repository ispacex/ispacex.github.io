---
title: "Теория категорий"
en: /math/category-theory/
description: "С чего начинать теорию категорий и куда идти дальше: сайты, статьи, книги от простых к трудным, курсы и видеолекции на русском и английском."
---

# Теория категорий

[Математика](/ru/math/) · [Вернуться на главную](/ru/)

Теория категорий говорит о математике через связи между объектами, а не через
то, из чего объекты сделаны: объект определяется тем, какие стрелки в него входят
и из него выходят. Ниже собраны материалы, по которым её удобно учить, с
пометкой, кому какой подойдёт.

Список составлен по подборке Ильи Молотова
[«Материалы по теории категорий»](https://molotovilya.space/статьи-и-заметки/математика/теория-категорий/1.-основы/материалы-по-теории-категорий/).
Она раньше лежала на `molotovilya.github.io/public_notes`, теперь переехала на
`molotovilya.space`. Там же лежит
[его цикл заметок](https://molotovilya.space/статьи-и-заметки/математика/теория-категорий/):
основы, внутренние конструкции (моно- и эпиморфизмы, pullback, экспоненциал,
классификатор подобъектов), внешние (функторы, пределы, лемма Йонеды,
сопряжённость) и приложения. Есть и видео к нему:
[«Что такое категория?»](https://www.youtube.com/watch?v=feBlY3HasNo).

## Сайты и блоги

* [Category Theory for Programmers](https://bartoszmilewski.com/2014/10/28/category-theory-for-programmers-the-preface/)
  Бартоша Милевского — книга, выходившая постами в блоге, объясняет через
  программирование. Часть глав переведена [на Хабре](https://habr.com/ru/users/leshabirukov/articles/).
* [Math3ma](https://www.math3ma.com/categories/category-theory) — блог Тай-Даная
  Брэдли с наглядными постами о функторах, естественных преобразованиях и пределах.
* На Хабре для первого знакомства:
  [«Теория категорий на JavaScript. Часть 1. Категория множеств»](https://habr.com/ru/companies/cit/articles/313254/)
  и [«Функторы, аппликативные функторы и монады в картинках»](https://habr.com/ru/articles/183150/).
* [nLab](https://ncatlab.org/nlab/show/category+theory) — математическая вики:
  строгие определения и связи между понятиями. Охват широкий, но новичка может
  отпугнуть.

## Статьи

Прикладная линия, теория совместного проектирования (co-design):

* A. Censi. [A Mathematical Theory of Co-Design](https://arxiv.org/abs/1512.08055) (2015)
* A. Censi. [Uncertainty in Monotone Co-Design Problems](https://arxiv.org/abs/1609.03103) (2017)
* G. Zardini et al. [Towards a Co-Design Framework for Future Mobility Systems](https://arxiv.org/abs/1910.07714) (2019)

## Книги

Книги идут от простых к трудным. Там, где есть русский перевод, указано.

### Начало

* Ю. Ченг (E. Cheng). [The Joy of Abstraction](https://www.cambridge.org/core/books/joy-of-abstraction/00D9AFD3046A406CB85D1AFF5450E657)
  («Восторг абстрактной математики»). Самое простое введение, с картинками и с
  самых основ. Начало немного затянуто.
* B. Fong, D. Spivak. [Seven Sketches in Compositionality](https://arxiv.org/abs/1803.05316)
  («Семь эскизов о композиционности», есть перевод). Сразу берётся за довольно
  сложные конструкции, зато в прикладном ключе. Хороша тем, кто что-то уже знает,
  но не видел, к чему это применить.
* F. W. Lawvere, S. Schanuel. Conceptual Mathematics: A First Introduction to Categories.
  Введение без формальной математики, на примерах и в диалогах. Для самого
  начала подходит лучше всего.
* B. Milewski. [Category Theory for Programmers](https://github.com/hmemcpy/milewski-ctfp-pdf)
  («Теория категорий для программистов», есть перевод). Практические примеры и
  связь с кодом.
* Р. Голдблатт. Топосы. Категорный анализ логики. Хорошее введение в основные
  конструкции, если читать до глав о топосах и логике.
* T.-D. Bradley. [What is Applied Category Theory?](https://arxiv.org/abs/1809.05923)
  Короткий текст о приложениях.

### Середина

* V. S. Krishnan. An Introduction to Category Theory.
* M. M. Fokkinga. A Gentle Introduction to Category Theory. Компактное введение с
  уклоном в информатику.
* S. Awodey. Category Theory. Стандартный университетский учебник.
* E. Riehl. [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf).
* J. Adámek, H. Herrlich, G. Strecker. [Abstract and Concrete Categories: The Joy of Cats](http://katmat.math.uni-bremen.de/acc/).
* B. Coecke, A. Kissinger. Picturing Quantum Processes («Изображение квантовых
  процессов», есть перевод). Больше о струнных диаграммах и квантовых
  вычислениях, но показывает в деле симметричные моноидальные категории.
* Н. А. Вавилов, А. Ю. Лузгарев. Лекции по теории категорий. Конспект лекций.
* M. Barr, C. Wells. Category Theory for Computing Science. Формальное погружение
  для информатиков.
* А. С. Гордиенко. [Теория категорий](https://teach-in.ru/file/synopsis/pdf/category-theory-MKv1.pdf).
  Конспект курса мехмата МГУ.

### Глубже

* S. Mac Lane. Categories for the Working Mathematician. Классика, требует
  подготовки.
* F. Borceux. Handbook of Categorical Algebra (три тома). Энциклопедический
  справочник.
* G. M. Kelly. Basic Concepts of Enriched Category Theory. Обогащённые категории.
* P. Freyd. Abelian Categories. Абелевы категории.
* A. Yekutieli. A Course on Derived Categories. Производные категории и
  гомологическая алгебра.
* E. Riehl. Categorical Homotopy Theory. Гомотопическая теория на языке категорий.

## Переводы Геннадия Чернышёва

Геннадий Чернышёв перевёл на русский язык десяток книг и несколько десятков статей
по теории категорий и функциональному программированию. Переводы лежат в его блоге
в pdf, обсуждать их можно в комментариях к записи. Ниже весь его
[список](<https://henrychern.wordpress.com/2021/10/20/переводы/>), у каждого перевода указан оригинал.

### Книги

* [7 эскизов о композиционности: приглашение к прикладной теории категорий](https://henrychern.wordpress.com/2019/02/06/fong-spivak-%d1%81%d0%b5%d0%bc%d1%8c-%d1%8d%d1%81%d0%ba%d0%b8%d0%b7%d0%be%d0%b2-%d0%bf%d0%be-%d0%ba%d0%be%d0%bc%d0%bf%d0%be%d0%b7%d0%b8%d1%86%d0%b8%d0%be%d0%bd%d0%bd%d0%be%d1%81%d1%82%d0%b8/) — B. Fong, D. Spivak; оригинал: [Seven Sketches in Compositionality: An Invitation to Applied Category Theory](https://arxiv.org/abs/1803.05316)
* [Введение в теорию категорий, ориентированное на языки программирования](https://henrychern.wordpress.com/2018/11/30/curien-%d0%b2%d0%b2%d0%b5%d0%b4%d0%b5%d0%bd%d0%b8%d0%b5-%d0%b2-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8e-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-%d0%be%d1%80%d0%b8%d0%b5%d0%bd%d1%82%d0%b8/) — P.-L. Curien; оригинал: [Category Theory: A Programming Language-Oriented Introduction](https://www.irif.fr/~mellies/mpri/mpri-ens/articles/curien-category-theory.pdf)
* [Гомотопическая теория типов](https://henrychern.wordpress.com/2017/11/03/%d0%b3%d0%be%d0%bc%d0%be%d1%82%d0%be%d0%bf%d0%b8%d1%87%d0%b5%d1%81%d0%ba%d0%b0%d1%8f-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d1%82%d0%b8%d0%bf%d0%be%d0%b2/) — The Univalent Foundations Program; оригинал: [Homotopy Type Theory: Univalent Foundations of Mathematics](https://homotopytypetheory.org/book/)
* [Дао функционального программирования](https://henrychern.wordpress.com/2022/09/23/milewski-%d0%b4%d0%b0%d0%be-%d1%84%d1%83%d0%bd%d0%ba%d1%86%d0%b8%d0%be%d0%bd%d0%b0%d0%bb%d1%8c%d0%bd%d0%be%d0%b3%d0%be-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%80%d0%be%d0%b2%d0%b0/) — B. Milewski; оригинал: [The Dao of Functional Programming](https://github.com/BartoszMilewski/Publications/)
* [Инициальные алгебры, терминальные коалгебры и теория неподвижных точек функторов](https://henrychern.wordpress.com/2021/06/30/adamek-milius-moss-%d0%b8%d0%bd%d0%b8%d1%86%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d1%8b-%d1%82%d0%b5%d1%80%d0%bc%d0%b8%d0%bd%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b/) — J. Adámek, S. Milius, L. Moss; оригинала в открытом доступе нет
* [Исчисление ко/концов](https://henrychern.wordpress.com/2021/08/29/loregian-%d0%b8%d1%81%d1%87%d0%b8%d1%81%d0%bb%d0%b5%d0%bd%d0%b8%d0%b5-%d0%ba%d0%be-%d0%ba%d0%be%d0%bd%d1%86%d0%be%d0%b2/) — F. Loregian; оригинал: [Coend Calculus](https://arxiv.org/abs/1501.02503)
* [Лекции по теории категорий](https://henrychern.wordpress.com/2017/10/15/%d0%bb%d0%b5%d0%ba%d1%86%d0%b8%d0%b8-%d0%bf%d0%be-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d0%b8-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-turi/) — D. Turi; оригинал: [Category Theory Lecture Notes](http://www.dcs.ed.ac.uk/home/dt/CT/)
* [Математика: форма и функция](https://henrychern.wordpress.com/2026/06/22/maclane-%d0%bc%d0%b0%d1%82%d0%b5%d0%bc%d0%b0%d1%82%d0%b8%d0%ba%d0%b0-%d1%84%d0%be%d1%80%d0%bc%d0%b0-%d0%b8-%d1%84%d1%83%d0%bd%d0%ba%d1%86%d0%b8%d1%8f/) — S. Mac Lane; оригинала в открытом доступе нет
* [Пучки в геометрии и логике: Введение в теорию топосов](https://henrychern.wordpress.com/2024/10/27/maclane-moerdijk-%d0%bf%d1%83%d1%87%d0%ba%d0%b8-%d0%b2-%d0%b3%d0%b5%d0%be%d0%bc%d0%b5%d1%82%d1%80%d0%b8%d0%b8-%d0%b8-%d0%bb%d0%be%d0%b3%d0%b8%d0%ba%d0%b5-%d0%b2%d0%b2%d0%b5%d0%b4%d0%b5%d0%bd%d0%b8/) — S. Mac Lane, I. Moerdijk; оригинала в открытом доступе нет
* [Стандарт языка Haskell 2010](https://henrychern.wordpress.com/2019/03/29/marlow-%d1%81%d1%82%d0%b0%d0%bd%d0%b4%d0%b0%d1%80%d1%82-%d1%8f%d0%b7%d1%8b%d0%ba%d0%b0-haskell-2010/) — S. Marlow (ed.); оригинал: [Haskell 2010 Language Report](https://www.haskell.org/definition/haskell2010.pdf)
* [Теория категорий для программистов](https://henrychern.wordpress.com/2022/09/15/%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-%d0%b4%d0%bb%d1%8f-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%81%d1%82%d0%be%d0%b2/) — B. Milewski; оригинал: [Category Theory for Programmers](https://github.com/hmemcpy/milewski-ctfp-pdf)
* [Теория темпоральных типов](https://henrychern.wordpress.com/2024/07/08/schultz-spivak-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d1%82%d0%b5%d0%bc%d0%bf%d0%be%d1%80%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d1%85-%d1%82%d0%b8%d0%bf%d0%be%d0%b2/) — P. Schultz, D. Spivak; оригинал: [Temporal Type Theory: A Topos-Theoretic Approach to Systems and Behavior](https://arxiv.org/abs/1710.10258)

### Статьи Бартоша Милевского

Больше всего переведено из блога Милевского: профункторы и оптика (линзы),
сопряжения, пределы и расширения Кана, пучки, всё с примерами на Haskell.

* [Аппликативные функторы](https://henrychern.wordpress.com/2024/01/17/milewski-%d0%b0%d0%bf%d0%bf%d0%bb%d0%b8%d0%ba%d0%b0%d1%82%d0%b8%d0%b2%d0%bd%d1%8b%d0%b5-%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b/); оригинал: [Applicative Functors](https://bartoszmilewski.com/2017/02/06/applicative-functors/)
* [Взвешенные копределы](https://henrychern.wordpress.com/2020/08/22/milewski-%d0%b2%d0%b7%d0%b2%d0%b5%d1%88%d0%b5%d0%bd%d0%bd%d1%8b%d0%b5-%d0%ba%d0%be%d0%bf%d1%80%d0%b5%d0%b4%d0%b5%d0%bb%d1%8b/); оригинал: [Weighted Colimits](https://bartoszmilewski.com/2020/07/20/weighted-colimits/)
* [Дефункционализация и теорема Фрейда](https://henrychern.wordpress.com/2020/08/22/milewski-%d0%b4%d0%b5%d1%84%d1%83%d0%bd%d0%ba%d1%86%d0%b8%d0%be%d0%bd%d0%b0%d0%bb%d0%b8%d0%b7%d0%b0%d1%86%d0%b8%d1%8f-%d0%b8-%d1%82%d0%b5%d0%be%d1%80%d0%b5%d0%bc%d0%b0-%d1%84%d1%80%d0%b5%d0%b9%d0%b4/); оригинал: [Defunctionalization and Freyd's Theorem](https://bartoszmilewski.com/2020/08/03/defunctionalization-and-freyds-theorem/)
* [Зависимая оптика](https://henrychern.wordpress.com/2021/10/09/milewski-%d0%b7%d0%b0%d0%b2%d0%b8%d1%81%d0%b8%d0%bc%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0/); оригинал: [Dependent Optics](https://bartoszmilewski.com/2021/09/04/dependent-optics/)
* [И тайное становится явным](https://henrychern.wordpress.com/2022/05/04/milewski-%d0%b8-%d1%82%d0%b0%d0%b9%d0%bd%d0%be%d0%b5-%d1%81%d1%82%d0%b0%d0%bd%d0%be%d0%b2%d0%b8%d1%82%d1%81%d1%8f-%d1%8f%d0%b2%d0%bd%d1%8b%d0%bc/); оригинал: [Teaching Optics through Conspiracy Theories](https://bartoszmilewski.com/2022/04/05/teaching-optics-through-conspiracy-theories/)
* [Инициальная алгебра как направленный копредел](https://henrychern.wordpress.com/2020/04/16/milewski-%d0%b8%d0%bd%d0%b8%d1%86%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d0%b0-%d0%ba%d0%b0%d0%ba-%d0%bd%d0%b0%d0%bf%d1%80%d0%b0%d0%b2%d0%bb%d0%b5%d0%bd%d0%bd/); оригинал: [Initial Algebra as Directed Colimit](https://bartoszmilewski.com/2020/04/09/initial-algebra-as-directed-colimit/)
* [Легализация композиции ко-монад](https://henrychern.wordpress.com/2025/01/06/milewski-%d0%bb%d0%b5%d0%b3%d0%b0%d0%bb%d0%b8%d0%b7%d0%b0%d1%86%d0%b8%d1%8f-%d0%ba%d0%be%d0%bc%d0%bf%d0%be%d0%b7%d0%b8%d1%86%d0%b8%d0%b8-%d0%ba%d0%be-%d0%bc%d0%be%d0%bd%d0%b0%d0%b4/); оригинал: [Legalizing Comonad Composition](https://bartoszmilewski.com/2025/01/04/legalizing-comonad-composition/)
* [Линейные линзы в Haskell](https://henrychern.wordpress.com/2024/02/19/milewski-%d0%bb%d0%b8%d0%bd%d0%b5%d0%b9%d0%bd%d1%8b%d0%b5-%d0%bb%d0%b8%d0%bd%d0%b7%d1%8b-%d0%b2-haskell/); оригинал: [Linear Lenses in Haskell](https://bartoszmilewski.com/2024/02/07/linear-lenses-in-haskell/)
* [Математика — это ваш страховой полис](https://henrychern.wordpress.com/2020/03/04/milevski-%d0%bc%d0%b0%d1%82%d0%b5%d0%bc%d0%b0%d1%82%d0%b8%d0%ba%d0%b0-%d1%8d%d1%82%d0%be-%d0%b2%d0%b0%d1%88-%d1%81%d1%82%d1%80%d0%b0%d1%85%d0%be%d0%b2%d0%be%d0%b9-%d0%bf%d0%be%d0%bb%d0%b8%d1%81/); оригинал: [Math is Your Insurance Policy](https://bartoszmilewski.com/2020/02/24/math-is-your-insurance-policy/)
* [Моноидальные катаморфизмы](https://henrychern.wordpress.com/2020/08/22/milewski-%d0%bc%d0%be%d0%bd%d0%be%d0%b8%d0%b4%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d0%ba%d0%b0%d1%82%d0%b0%d0%bc%d0%be%d1%80%d1%84%d0%b8%d0%b7%d0%bc%d1%8b/); оригинал: [Monoidal Catamorphisms](https://bartoszmilewski.com/2020/06/15/monoidal-catamorphisms/)
* [Мощь сопряжений](https://henrychern.wordpress.com/2019/12/18/milewski-%d0%bc%d0%be%d1%89%d1%8c-%d1%81%d0%be%d0%bf%d1%80%d1%8f%d0%b6%d0%b5%d0%bd%d0%b8%d0%b9/); оригинал: [The Power of Adjunctions](https://bartoszmilewski.com/2019/09/20/the-power-of-adjunctions/)
* [Нейронные сети, пред-линзы и тройные модули Тамбары](https://henrychern.wordpress.com/2024/03/26/milewski-%d0%bd%d0%b5%d0%b9%d1%80%d0%be%d0%bd%d0%bd%d1%8b%d0%b5-%d1%81%d0%b5%d1%82%d0%b8-%d0%bf%d1%80%d0%b5%d0%b4-%d0%bb%d0%b8%d0%bd%d0%b7%d1%8b-%d0%b8-%d1%82%d1%80%d0%be%d0%b9%d0%bd%d1%8b%d0%b5/); оригинал: [Neural Networks, Pre-lenses, and Triple Tambara Modules](https://bartoszmilewski.com/2024/03/22/neural-networks-pre-lenses-and-triple-tambara-modules/)
* [Неподвижные точки и диагональный метод](https://henrychern.wordpress.com/2019/12/23/milewski/); оригинал: [Fixed Points and Diagonal Arguments](https://bartoszmilewski.com/2019/11/06/fixed-points-and-diagonal-arguments/)
* [Оптика для работающего математика](https://henrychern.wordpress.com/2021/10/07/milewski-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%b4%d0%bb%d1%8f-%d1%80%d0%b0%d0%b1%d0%be%d1%82%d0%b0%d1%8e%d1%89%d0%b5%d0%b3%d0%be-%d0%bc%d0%b0%d1%82%d0%b5%d0%bc%d0%b0%d1%82%d0%b8%d0%ba%d0%b0/); оригинал: [Optics for the Working Mathematician](https://bartoszmilewski.com/2021/09/08/optics-for-the-working-mathematician/)
* [Оптика на ко-предпучках](https://henrychern.wordpress.com/2022/03/30/milewski-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%bd%d0%b0-%d0%ba%d0%be-%d0%bf%d1%80%d0%b5%d0%b4%d0%bf%d1%83%d1%87%d0%ba%d0%b0%d1%85/); оригинал: [Co-Presheaf Optics](https://bartoszmilewski.com/2021/12/28/co-presheaf-optics/)
* [Полиномиальная линза](https://henrychern.wordpress.com/2022/03/30/milewski-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd%d0%be%d0%bc%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%bb%d0%b8%d0%bd%d0%b7%d0%b0/); оригинал: [PolyLens](https://bartoszmilewski.com/2021/12/07/polylens/)
* [Поточечные расширения Кана](https://henrychern.wordpress.com/2018/08/30/milewski-%d0%bf%d0%be%d1%82%d0%be%d1%87%d0%b5%d1%87%d0%bd%d1%8b%d0%b5-%d1%80%d0%b0%d1%81%d1%88%d0%b8%d1%80%d0%b5%d0%bd%d0%b8%d1%8f-%d0%ba%d0%b0%d0%bd%d0%b0/); оригинал: [Pointwise Kan Extensions](https://bartoszmilewski.com/2018/01/23/pointwise-kan-extensions/)
* [Предпучки, пучки, покрытия, сайты и топология](https://henrychern.wordpress.com/2024/10/08/milewski-%d0%bf%d1%80%d0%b5%d0%b4%d0%bf%d1%83%d1%87%d0%ba%d0%b8-%d0%bf%d1%83%d1%87%d0%ba%d0%b8-%d0%bf%d0%be%d0%ba%d1%80%d1%8b%d1%82%d0%b8%d1%8f-%d1%81%d0%b0%d0%b9%d1%82%d1%8b-%d0%b8-%d1%82%d0%be/); оригинал: [Presheaves and Topology, Sheaves and Topology, Coverages and Sites and three more posts](https://bartoszmilewski.com/2024/08/07/presheaves-and-topology/)
* [Программирование с использованием универсальных конструкций](https://henrychern.wordpress.com/2019/12/09/milewski-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%80%d0%be%d0%b2%d0%b0%d0%bd%d0%b8%d0%b5-%d1%81-%d0%b8%d1%81%d0%bf%d0%be%d0%bb%d1%8c%d0%b7%d0%be%d0%b2%d0%b0%d0%bd%d0%b8%d0%b5%d0%bc/); оригинал: [Programming with Universal Constructions](https://bartoszmilewski.com/2019/07/03/programming-with-universal-constructions/)
* [Промонады, стрелки и нотация Эйнштейна для профункторов](https://henrychern.wordpress.com/2019/11/14/milewski-%d0%bf%d1%80%d0%be%d0%bc%d0%be%d0%bd%d0%b0%d0%b4%d1%8b-%d1%81%d1%82%d1%80%d0%b5%d0%bb%d0%ba%d0%b8-%d0%b8-%d0%bd%d0%be%d1%82%d0%b0%d1%86%d0%b8%d1%8f-%d1%8d%d0%b9%d0%bd%d1%88%d1%82%d0%b5/); оригинал: [Promonads, Arrows, and Einstein Notation for Profunctors](https://bartoszmilewski.com/2019/03/27/promonads-arrows-and-einstein-notation-for-profunctors/)
* [Профункторная оптика](https://henrychern.wordpress.com/2018/11/02/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0/); оригинал: [Profunctor Optics: The Categorical View](https://bartoszmilewski.com/2017/07/07/profunctor-optics-the-categorical-view/)
* [Профункторное оснащение](https://henrychern.wordpress.com/2026/05/01/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%be%d0%b5-%d0%be%d1%81%d0%bd%d0%b0%d1%89%d0%b5%d0%bd%d0%b8%d0%b5/); оригинал: [Profunctor Equipment and the posts that follow it](https://bartoszmilewski.com/2026/04/24/profunctor-equipment/)
* [Профункторное представление полиномиальных линз](https://henrychern.wordpress.com/2022/03/30/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%be%d0%b5-%d0%bf%d1%80%d0%b5%d0%b4%d1%81%d1%82%d0%b0%d0%b2%d0%bb%d0%b5%d0%bd%d0%b8%d0%b5-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd/); оригинал: [Profunctor Representation of a Polynomial Lens](https://bartoszmilewski.com/2021/12/10/profunctor-representation-of-a-polynomial-lens/)
* [Профункторный полиморфизм](https://henrychern.wordpress.com/2018/11/02/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d1%8b%d0%b9-%d0%bf%d0%be%d0%bb%d0%b8%d0%bc%d0%be%d1%80%d1%84%d0%b8%d0%b7%d0%bc/); оригинал: [Profunctor Polymorphism](https://bartoszmilewski.com/2016/08/16/profunctor-polymorphism/)
* [Профункторы как отношения](https://henrychern.wordpress.com/2018/11/02/milewski-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b-%d0%ba%d0%b0%d0%ba-%d0%be%d1%82%d0%bd%d0%be%d1%88%d0%b5%d0%bd%d0%b8%d1%8f/); оригинал: [Profunctors as Relations](https://bartoszmilewski.com/2016/07/25/profunctors-as-relations/)
* [Расслоения, расщепления и линзы](https://henrychern.wordpress.com/2019/12/19/milewski-%d1%80%d0%b0%d1%81%d1%81%d0%bb%d0%be%d0%b5%d0%bd%d0%b8%d1%8f-%d1%80%d0%b0%d1%81%d1%89%d0%b5%d0%bf%d0%bb%d0%b5%d0%bd%d0%b8%d1%8f-%d0%b8-%d0%bb%d0%b8%d0%bd%d0%b7%d1%8b/); оригинал: [Fibrations, Cleavages and Lenses](https://bartoszmilewski.com/2019/10/09/fibrations-cleavages-and-lenses/)
* [Свободные моноидальные функторы и профункторы](https://henrychern.wordpress.com/2019/05/27/milewski-%d1%81%d0%b2%d0%be%d0%b1%d0%be%d0%b4%d0%bd%d1%8b%d0%b5-%d0%bc%d0%be%d0%bd%d0%be%d0%b8%d0%b4%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b/); оригинал: [Free Monoidal Functors; Free Monoidal Profunctors](https://bartoszmilewski.com/2018/02/17/free-monoidal-functors/)
* [Свободный моноид из свободной алгебры](https://henrychern.wordpress.com/2018/11/12/milewski-%d1%81%d0%b2%d0%be%d0%b1%d0%be%d0%b4%d0%bd%d1%8b%d0%b9-%d0%bc%d0%be%d0%bd%d0%be%d0%b8%d0%b4-%d0%b8%d0%b7-%d1%81%d0%b2%d0%be%d0%b1%d0%be%d0%b4%d0%bd%d0%be%d0%b9-%d0%b0%d0%bb%d0%b3%d0%b5/); оригинал: [Free Monoid from Free Algebra, parts 1 and 2](https://bartoszmilewski.com/2018/07/30/free-monoid-from-free-algebra-part-1/)
* [Теорема Фрейда о сопряженном функторе](https://henrychern.wordpress.com/2020/08/22/milewski-%d1%82%d0%b5%d0%be%d1%80%d0%b5%d0%bc%d0%b0-%d1%84%d1%80%d0%b5%d0%b9%d0%b4%d0%b0-%d0%be-%d1%81%d0%be%d0%bf%d1%80%d1%8f%d0%b6%d0%b5%d0%bd%d0%bd%d0%be%d0%bc-%d1%84%d1%83%d0%bd%d0%ba%d1%82/); оригинал: [Freyd's Adjoint Functor Theorem](https://bartoszmilewski.com/2020/07/22/freyds-adjoint-functor-theorem/)
* [Типы тождественностей и их моделирование](https://henrychern.wordpress.com/2025/10/28/milewski-%d1%82%d0%b8%d0%bf%d1%8b-%d1%82%d0%be%d0%b6%d0%b4%d0%b5%d1%81%d1%82%d0%b2%d0%b5%d0%bd%d0%bd%d0%be%d1%81%d1%82%d0%b5%d0%b9-%d0%b8-%d0%b8%d1%85-%d0%bc%d0%be%d0%b4%d0%b5%d0%bb%d0%b8%d1%80/); оригинал: [Identity Types; Modeling Identity Types](https://bartoszmilewski.com/2025/09/22/identity-types/)
* [Траверсальная оптика и полиномиальные функторы](https://henrychern.wordpress.com/2021/04/20/milewski-%d1%82%d1%80%d0%b0%d0%b2%d0%b5%d1%80%d1%81%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%b8-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd%d0%be%d0%bc%d0%b8%d0%b0%d0%bb%d1%8c/); оригинал: [Traversal Optics and Polynomial Functors](https://github.com/BartoszMilewski/Publications/blob/master/Traversals.pdf)
* [Упражнение на когерентность](https://henrychern.wordpress.com/2024/01/12/milewski-%d1%83%d0%bf%d1%80%d0%b0%d0%b6%d0%bd%d0%b5%d0%bd%d0%b8%d0%b5-%d0%bd%d0%b0-%d0%ba%d0%be%d0%b3%d0%b5%d1%80%d0%b5%d0%bd%d1%82%d0%bd%d0%be%d1%81%d1%82%d1%8c/); оригинал: [Exercise in Coherence](https://bartoszmilewski.com/2023/09/19/exercise-in-coherence/)
* [Фильтрованные копределы](https://henrychern.wordpress.com/2019/12/10/__trashed/); оригинал: [Filtered Colimits](https://bartoszmilewski.com/2019/07/04/filtered-colimits/)

### Статьи других авторов

* [Алгебраические базы данных](https://henrychern.wordpress.com/2018/08/16/spivak-%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d0%b0%d0%b8%d1%87%d0%b5%d1%81%d0%ba%d0%b8%d0%b5-%d0%b1%d0%b0%d0%b7%d1%8b-%d0%b4%d0%b0%d0%bd%d0%bd%d1%8b%d1%85/) — P. Schultz, D. Spivak, C. Vasilakopoulou, R. Wisnesky; оригинал: [Algebraic Databases](https://arxiv.org/abs/1602.03501)
* [Аппликативное программирование с эффектами](https://henrychern.wordpress.com/2020/02/06/mcbridge-paterson-%d0%b0%d0%bf%d0%bf%d0%bb%d0%b8%d0%ba%d0%b0%d1%82%d0%b8%d0%b2%d0%bd%d0%be%d0%b5-%d0%bf%d1%80%d0%be%d0%b3%d1%80%d0%b0%d0%bc%d0%bc%d0%b8%d1%80%d0%be%d0%b2%d0%b0%d0%bd%d0%b8%d0%b5/) — C. McBride, R. Paterson; оригинал: [Applicative Programming with Effects](http://strictlypositive.org/IdiomLite.pdf)
* [Бесплатные теоремы](https://henrychern.wordpress.com/2017/11/22/freetrm-%d0%b1%d0%b5%d1%81%d0%bf%d0%bb%d0%b0%d1%82%d0%bd%d1%8b%d0%b5-%d1%82%d0%b5%d0%be%d1%80%d0%b5%d0%bc%d1%8b/) — P. Wadler; оригинал: [Theorems for Free!](https://people.mpi-sws.org/~dreyer/tor/papers/wadler.pdf)
* [Полиномиальные функторы и деревья](https://henrychern.wordpress.com/2026/08/25/kock-%d0%bf%d0%be%d0%bb%d0%b8%d0%bd%d0%be%d0%bc%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d1%8b-%d0%b8-%d0%b4%d0%b5%d1%80%d0%b5%d0%b2%d1%8c%d1%8f/) — J. Kock; оригинал: [Polynomial Functors and Trees](https://arxiv.org/abs/0807.2874)
* [Профункторная оптика: категорная актуализация](https://henrychern.wordpress.com/2022/03/28/%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%b0%d0%ba%d1%82/) — B. Clarke, D. Elkins, J. Gibbons, F. Loregian, B. Milewski, E. Pillmore, M. Román; оригинал: [Profunctor Optics, a Categorical Update](https://arxiv.org/abs/2001.07488)
* [Профункторная оптика: модульные средства доступа к данным](https://henrychern.wordpress.com/2020/02/17/gibbons-pickering-wu-%d0%bf%d1%80%d0%be%d1%84%d1%83%d0%bd%d0%ba%d1%82%d0%be%d1%80%d0%bd%d0%b0%d1%8f-%d0%be%d0%bf%d1%82%d0%b8%d0%ba%d0%b0-%d0%bc%d0%be%d0%b4%d1%83%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5/) — M. Pickering, J. Gibbons, N. Wu; оригинал: [Profunctor Optics: Modular Data Accessors](https://arxiv.org/abs/1703.10857)
* [Симплициальные объекты в иллюстрациях](https://henrychern.wordpress.com/2026/08/17/friedman-%d1%81%d0%b8%d0%bc%d0%bf%d0%bb%d0%b8%d1%86%d0%b8%d0%b0%d0%bb%d1%8c%d0%bd%d1%8b%d0%b5-%d0%be%d0%b1%d1%8a%d0%b5%d0%ba%d1%82%d1%8b-%d0%b2-%d0%b8%d0%bb%d0%bb%d1%8e%d1%81%d1%82%d1%80%d0%b0%d1%86/) — G. Friedman; оригинал: [An Elementary Illustrated Introduction to Simplicial Sets](https://arxiv.org/abs/0809.4221)
* [Теория категорий в обозначениях струнных диаграмм](https://henrychern.wordpress.com/2018/10/30/marsden-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8%d0%b9-%d0%b2-%d0%be%d0%b1%d0%be%d0%b7%d0%bd%d0%b0%d1%87%d0%b5%d0%bd%d0%b8%d1%8f%d1%85-%d1%81%d1%82%d1%80/) — D. Marsden; оригинал: [Category Theory Using String Diagrams](https://arxiv.org/abs/1401.7220)
* [Топология и теория высших категорий](https://henrychern.wordpress.com/2019/01/04/leinster-%d1%82%d0%be%d0%bf%d0%be%d0%bb%d0%be%d0%b3%d0%b8%d1%8f-%d0%b8-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d0%b2%d1%8b%d1%81%d1%88%d0%b8%d1%85-%d0%ba%d0%b0%d1%82%d0%b5%d0%b3%d0%be%d1%80%d0%b8/) — T. Leinster; оригинал: [Topology and Higher-Dimensional Category Theory: the Rough Idea](https://arxiv.org/abs/math/0106240)
* [Универсальная коалгебра](https://henrychern.wordpress.com/2018/01/08/rutten-%d1%83%d0%bd%d0%b8%d0%b2%d0%b5%d1%80%d1%81%d0%b0%d0%bb%d1%8c%d0%bd%d0%b0%d1%8f-%d0%ba%d0%be%d0%b0%d0%bb%d0%b3%d0%b5%d0%b1%d1%80%d0%b0-%d1%82%d0%b5%d0%be%d1%80%d0%b8%d1%8f-%d1%81%d0%b8%d1%81/) — J. J. M. M. Rutten; оригинал: [Universal Coalgebra: A Theory of Systems](https://www.sciencedirect.com/science/article/pii/S0304397500000566)

## Курсы и видеолекции

На русском:

* [Теория категорий](https://www.youtube.com/playlist?list=PL_5UUSbdLWdQe-gbNt-DFgzGUbS3pRnh4)
  (Виталий Брагилевский). Спецкурс для младших курсов: изложение свободное,
  примеры несложные.
* [Теория категорий](https://www.youtube.com/playlist?list=PLcsjsqLLSfNDCuWtrjj6M7VucQjD-VVv4)
  (Алексей Гордиенко, МГУ). Обычный академический курс, формальный и
  систематический; к нему конспект, указанный выше.

На английском:

* [Category Theory for Programmers](https://www.youtube.com/playlist?list=PLbgaMIhjbmEnaH_LTkxLI7FMa2HsnawM_)
  (Бартош Милевский). Видеокурс к одноимённой книге, около тридцати лекций.
* [Category Theory Foundations](https://www.youtube.com/playlist?list=PLGCr8P_YncjVjwAxrifKgcQYtbZ3zuPlb)
  (Стив Ауди). Систематический курс с доказательствами.
* [@CategoryTheoryProofs](https://www.youtube.com/@CategoryTheoryProofs/videos)
  — канал с широким охватом тем.
* [Applied Category Theory](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/)
  (MIT, Дэвид Спивак и Брендан Фонг) — курс по книге «Семь эскизов».
* [Applied Category Theory](https://forum.azimuthproject.org/categories/applied-category-theory-course)
  (Джон Баэз, форум Azimuth) — другой курс прикладной теории категорий.
