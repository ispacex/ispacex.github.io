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

## Статьи и переводы

На [сайте Геннадия Чернышёва](https://henrychern.wordpress.com/2021/10/20/переводы/)
собраны его переводы книг и статей по функциональному программированию и теории
категорий: «Семь эскизов о композиционности», «Теория категорий для
программистов» Милевского, «Дао функционального программирования», «Гомотопическая
теория типов», статьи о пучках, топосах, высших категориях и струнных диаграммах.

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
