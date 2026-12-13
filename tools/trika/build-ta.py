#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""«Тантралока» — в страницы Jekyll под /ksh/ta/ и /en/ksh/ta/.

Санскрит берётся из файла собрания IAST: 37 глав, 5849 строф. Перевод — со
страниц источника, где его сделал **Габриэль Pradīpaka**, и вместе с переводом
оттуда переносится деванагари:

* по-английски он перевёл все 37 глав — они ложатся на /en/ksh/ta/;
* по-русски — главы 1–16. Они ложатся на /ksh/ta/, а у глав 17–37 там стоит
  его английский: русского у него пока нет, и одна транслитерация без перевода
  отсылала бы читать на сайт источника, где текст читается плохо.

Ни строки перевода здесь не сделано нами: это перенос, а не перевод. От каждой
главы стоит ссылка на неё же у источника. Английские страницы глав собираются
здесь, а не tools/translate.py: прогонять перевод через машину незачем, когда
авторский английский есть.

    python3 tools/trika/build-ta.py            # собрать ksh/ta/
    python3 tools/trika/build-ta.py --check    # только сверить, ничего не писать

Собрание лежит вне репозитория; путь задаётся --src, по умолчанию берётся из
~/Downloads. Русские страницы источника кладёт в tools/trika/src/ скрипт
ta-ru-scan.py, разбирает — ta-ru.py.

Единица страницы — строфа: указатель поиска собирает Jekyll, а он режет
содержимое на абзацы по пустой строке, и попадание должно указывать на строфу,
а не на главу в триста строф. Якорь у абзаца — его `id`, и по нему же
`ksh/ta/search-index.json` ведёт из выдачи.

Перевод стоит не при каждой строфе, а при **группе**: сколько строф источник
свёл в один абзац, к стольким и относится его перевод (см. ta-ru.py). Чаще
всего в группе одна строфа.
"""
import argparse
import os
import re
import subprocess
import sys

import importlib.util
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# Имя файла с дефисом обычным import не берётся, а переименовывать его незачем:
# в tools/trika/ все скрипты названы через дефис.
ta_ru = _load('ta_ru', os.path.join(HERE, 'ta-ru.py'))

sys.path.insert(0, os.path.dirname(HERE))
from common.page import markup
from common.check import verify
import words
OUT = os.path.join(ROOT, 'ksh', 'ta')
EN_OUT = os.path.join(ROOT, 'en', 'ksh', 'ta')
SRC = os.path.expanduser(
    '~/Downloads/Trika_Scriptures_IAST_transliteration/Tantrāloka/Tantrāloka.rtf')
NODE = 'https://www.sanskrit-trikashaivism.com/%s/node/%d'

HEAD = re.compile(r'^Āhnika\s+(\d+)\s*[–—-]\s*(.+)$')
NUM = re.compile(r'\|\|(\d+)\.(\d+)\|\|[\s\]]*$')
# «Atha śrītantrāloke saptadaśamāhnikam|» — открывающая строка главы. Порядковое
# числительное стоит то отдельным словом, то приросшим к предыдущему через
# авагра́ху: «śrītantrāloke'ṣṭāviṁśamāhnikam». Поэтому между началом и концом
# строки — что угодно, лишь бы недлинное.
#
# Кончается «tantrāloka» то на «e», то на «a»: перед словом на «e» сандхи
# оставляет «a» — «Atha śrītantrāloka ekādaśamāhnikam|». Требуй «e» — и пять
# глав (11, 19, 21, 29, 31) останутся без открывающей строки, а она прирастёт
# к их первой строфе.
OPENING = re.compile(r'^Atha śrītantrālok[ae]\b.{0,40}māhnikam\|$')
CLOSING = re.compile(r'\|\|\s*$')

# Глава → страницы источника. Русский перевод у Габриэля доведён до 16-й главы
# включительно; дальше страницы есть, но перевода на них нет (VS-13, проверено
# tools/trika/ta-ru-scan.py). Ссылка ведёт на первую страницу главы: у длинных
# глав источник делит её на части, и они связаны между собой.
SOURCE = {
    1: 582, 2: 857, 3: 858, 4: 860, 5: 862, 6: 863, 7: 865, 8: 866, 9: 869,
    10: 871, 11: 873, 12: 874, 13: 875, 14: 878, 15: 879, 16: 883, 17: 885,
    18: 886, 19: 887, 20: 888, 21: 889, 22: 890, 23: 891, 24: 892, 25: 893,
    26: 894, 27: 895, 28: 896, 29: 899, 30: 901, 31: 902, 32: 903, 33: 904,
    34: 905, 35: 906, 36: 907, 37: 908,
}
RUSSIAN_THROUGH = 16


def read(path):
    """Текст собрания: .rtf разворачивается textutil, .txt берётся как есть."""
    if path.endswith('.rtf'):
        return subprocess.run(['textutil', '-convert', 'txt', '-stdout', path],
                              check=True, capture_output=True).stdout.decode('utf-8')
    return open(path, encoding='utf-8').read()


def parse(text):
    """Собрание → главы: номер, имя, открывающая строка, строфы, колофон.

    Строфа кончается номером вида ||17.3||, и до него может идти сколько
    угодно строк — обычно две. Всё, что не строфа: заголовок главы, её
    открывающая строка «Atha śrītantrāloke...» и колофон, кончающийся на ||
    без номера.
    """
    chapters, cur, buf = [], None, []
    for raw in text.split('\n'):
        line = raw.strip()
        if not line or line == 'Tantrāloka' or line.startswith('http'):
            continue
        m = HEAD.match(line)
        if m:
            cur = {'no': int(m.group(1)), 'name': m.group(2).strip(),
                   'opening': None, 'stanzas': [], 'closing': None}
            chapters.append(cur)
            buf = []
            continue
        if cur is None:
            raise SystemExit('строка до первого заголовка главы: %r' % line)
        if OPENING.match(line) and not buf:
            cur['opening'] = line
            continue
        buf.append(line)
        m = NUM.search(line)
        if m:
            cur['stanzas'].append((int(m.group(1)), int(m.group(2)), buf))
            buf = []
        elif CLOSING.search(line):
            cur['closing'] = ' '.join(buf)
            buf = []
    if buf:
        raise SystemExit('хвост без номера строфы: %r' % buf[:2])
    return chapters


# Любой номер строфы — «||1||» у источника, «||1.1||» в собрании.
ANYNUM = re.compile(r'\|\|[\d.\s-]+\|\|')


def flat(t):
    """Транслитерация без номеров, пробелов и разнобоя в апострофах."""
    t = unicodedata.normalize('NFC', ANYNUM.sub('', t))
    t = re.sub(r'[\s\u00a0\[\]]+', '', t)
    return t.replace('\u2019', "'").replace('\u2018', "'").lower()


def merge(chapters, groups):
    """Кладёт перевод к строфам и возвращает, что при этом не сошлось.

    Сверка здесь не формальность, а единственное доказательство, что перевод
    лёг на свою строфу: собрание и страницы источника — разные файлы, и
    совпасть построчно они могут только если группа стоит там, где мы её
    поставили.

    Заодно эта же сверка вытаскивает вводную строку, которую собрание приклеило
    к первой строфе. У 3-й и 16-й глав перед первой строфой стоит ещё одна
    строка на «Atha…», у источника — отдельным абзацем со своим переводом; в
    собрании она попала в строфу 1, потому что номера не несёт. Что именно
    приклеилось, видно из расхождения: лишнее — ровно тот кусок, которого нет у
    источника.
    """
    bad = []
    by_no = {ch['no']: ch for ch in chapters}
    for no, page in sorted(groups.items()):
        ch, gs = by_no[no], page['groups']
        ch['pre'] = {flat(' '.join(p['iast'])): p['text'] for p in page['pre']}
        at = {s: lines for _, s, lines in ch['stanzas']}
        for g in gs:
            want = ' '.join(' '.join(at.get(n, [])) for n in g['nums'])
            if flat(want) != flat(' '.join(g['iast'])):
                extra = peel(ch, g, at)
                if extra is None:
                    bad.append('глава %d, строфы %s: собрание и источник расходятся'
                               % (no, g['nums'][:4]))
                    continue
            deva = relines(g, at)
            for n in g['nums']:
                d = deva.get(n, [])
                if d and len(d) != len(at.get(n, [])):
                    odd.append('%d.%d: строк деванагари %d, транслитерации %d'
                               % (no, n, len(d), len(at.get(n, []))))
                ch.setdefault('deva', {})[n] = d
            ch.setdefault('tr', []).append(g)
    return bad


def relines(g, at):
    """Строки деванагари — по строфам так же, как строки транслитерации.

    Номер стоит в конце строфы, и по нему деванагари группы режется на строфы.
    Но издания изредка ставят его на полстроки раньше или позже, чем собрание:
    в 9-й главе строка «नियतिर्नास्ति वैरिञ्चे…» у источника попадает под номер 45,
    а в собрании она открывает 46-ю. Строк при этом столько же — значит,
    расходится только место номера, и делить надо по собранию: деванагари
    стоит на странице **над** своей транслитерацией, и разъехаться им нельзя.

    Где строк не поровну (собрание изредка сводит обе половины строфы в одну
    строку), деление остаётся как есть: там расходится сам текст, а не номер.
    """
    total_d = sum(len(g['deva'].get(n, [])) for n in g['nums'])
    total_i = sum(len(at.get(n, [])) for n in g['nums'])
    if total_d != total_i or not total_d:
        return g['deva']
    flatd = [l for n in g['nums'] for l in g['deva'].get(n, [])]
    out, i = {}, 0
    for n in g['nums']:
        k = len(at.get(n, []))
        out[n] = flatd[i:i + k]
        i += k
    return out


# Места, где строк деванагари и транслитерации не поровну: там расходятся сами
# издания, и починить это перестановкой строк нельзя.
odd = []


def peel(ch, g, at):
    """Отделяет вводную строку, приклеенную собранием к первой строфе."""
    if g['nums'][:1] != [1]:
        return None
    lines = at[1]
    for k in range(1, len(lines)):
        rest = lines[k:] + [' '.join(at.get(n, [])) for n in g['nums'][1:]]
        if flat(' '.join(rest)) == flat(' '.join(g['iast'])):
            ch['extra'] = lines[:k]
            at[1] = lines[k:]
            for i, (c, s, ls) in enumerate(ch['stanzas']):
                if s == 1:
                    ch['stanzas'][i] = (c, s, lines[k:])
            return lines[:k]
    return None


def check(chapters):
    """Разбор сошёлся с собранием — или не собирать вовсе."""
    bad = []
    if len(chapters) != 37:
        bad.append('глав %d, а не 37' % len(chapters))
    for ch in chapters:
        for i, (c, s, _) in enumerate(ch['stanzas'], 1):
            if c != ch['no']:
                bad.append('в главе %d строфа помечена %d.%d' % (ch['no'], c, s))
                break
        nums = [s for _, s, _ in ch['stanzas']]
        if nums != sorted(nums):
            bad.append('в главе %d строфы не по порядку' % ch['no'])
        if not nums:
            bad.append('в главе %d нет строф' % ch['no'])
    return bad


def stanzas_word(n):
    """«1 строфа», «332 строфы», «5849 строф» — по последним цифрам числа."""
    if 11 <= n % 100 <= 14:
        return 'строф'
    return {1: 'строфа', 2: 'строфы', 3: 'строфы', 4: 'строфы'}.get(n % 10, 'строф')


def esc(line):
    """Строка санскрита внутри HTML: экранируется только то, что ломает разметку."""
    return line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wall(lines, cls, lang=''):
    return '<span class="%s"%s>%s</span>' % (cls, lang, '<br />\n'.join(esc(l) for l in lines))


def stanza_html(c, s, iast, deva):
    """Строфа — один абзац исходника, чтобы указатель поиска взял её целиком.

    Номер стоит ссылкой на самого себя: это и якорь, и способ сослаться на
    строфу. Класса `nosearch` на нём нет намеренно — он выбрасывает из
    указателя весь абзац, а выбросить надо было бы одно число.

    Деванагари есть только у глав 1–16: оно переносится вместе с переводом со
    страниц источника. У собрания, откуда взята транслитерация, деванагари нет
    вовсе.
    """
    body = []
    if deva:
        body.append(wall(deva, 'pv-sa', ' lang="sa"'))
    body.append(wall(iast, 'pv-iast'))
    return ('<p class="ta-st" id="v%d.%d"><a class="ta-num" href="#v%d.%d">%d.%d</a> '
            '%s</p>' % (c, s, c, s, c, s, '<br />\n'.join(body)))


def label(c, nums):
    """Подпись перевода: «2.1» при одной строфе, «1.116–121» при группе."""
    if len(nums) == 1:
        return '%d.%d' % (c, nums[0])
    return '%d.%d–%d' % (c, nums[0], nums[-1])


def tr_html(c, nums, paras, link=None, lang=None):
    """Перевод группы строф — отдельными абзацами, с подстрочником.

    Абзац перевода — своя находка в поиске, со своим якорем: запрос по-русски
    должен приводить к переводу, а не к началу главы. Якорь у первого абзаца
    группы — `t<глава>.<первая строфа>`; ссылка на него стоит подписью слева,
    там же, где у строфы её номер.

    Санскритское слово идёт подстрочником над своим русским, как на /ksh/pv/ и
    /ksh/tantrasara/: скобка через каждое второе слово рвала фразу.
    """
    out = []
    for i, t in enumerate(paras):
        # Якорь есть у каждого абзаца, а не только у первого: находка в поиске
        # должна вести к тому абзацу, где нашлось. Продолжения группы номера
        # не повторяют — иначе выйдет, будто это перевод другой строфы.
        ident = 't%d.%d' % (c, nums[0]) if i == 0 else 't%d.%d-%d' % (c, nums[0], i + 1)
        mark = ('<a class="ta-num" href="#%s">%s</a>' % (ident, label(c, nums))
                if i == 0 else '<a class="ta-num ta-cont" href="#%s">·</a>' % ident)
        # Тело абзаца — в своём <span>, и это не украшение: номер и текст стоят
        # двумя колонками сетки, а сетка раскладывает по ячейкам **каждого**
        # своего ребёнка. Без обёртки каждый подстрочник стал бы ячейкой, и
        # абзац рассыпался бы на слова.
        out.append('<p class="ta-tr" id="%s"%s markdown="1">%s<span class="ta-body">%s</span></p>'
                   % (ident, ' lang="%s"' % lang if lang else '', mark,
                      markup(t, link or words.link).replace('\n', '<br />\n')))
    return out


# Подписи страниц на двух языках. Русская страница главы 17–37 несёт
# английский перевод — и говорит об этом прямо, а не выдаёт его за русский.
TEXT = {
    'ru': {
        'home': '/ksh/ta/', 'title': 'Тантралока, глава %d — %s', 'head': 'Глава %d — %s',
        'crumbs': ['[КШ](/ksh/)', '[Тантралока](/ksh/ta/)',
                   '[Словарь терминов](/ksh/ta/glossary/)', '[Поиск по сайту](/search/)'],
        'what': {'ru': 'деванагари, транслитерация IAST и русский перевод',
                 'en': 'деванагари, транслитерация IAST и английский перевод автора — '
                       'по-русски этой главы у него пока нет'},
        'where': {'ru': 'эта глава у источника', 'en': 'эта глава у источника'},
        'back': 'Тантралока', 'chapter': 'Глава %d — %s', 'word': stanzas_word,
    },
    'en': {
        'home': '/en/ksh/ta/', 'title': 'Tantrāloka, chapter %d — %s', 'head': 'Chapter %d — %s',
        'crumbs': ['[Kashmir Shaivism](/en/ksh/)', '[Tantrāloka](/en/ksh/ta/)',
                   '[Glossary](/en/ksh/ta/glossary/)', '[Site search](/en/search/)'],
        'what': {'en': 'Devanagari, IAST transliteration and English translation'},
        'where': {'en': 'this chapter at the source'},
        'back': 'Tantrāloka', 'chapter': 'Chapter %d — %s',
        'word': lambda n: 'stanza' if n == 1 else 'stanzas',
    },
}


def en_link(word):
    """Ссылка на словарь с английской страницы — в английский словарь."""
    href = words.link(word)
    return href.replace('/ksh/', '/en/ksh/', 1) if href else None


def chapter_page(ch, prev, nxt, lang='ru'):
    L = TEXT[lang]
    tr = ch.get('tr_lang', lang)
    src = NODE % (tr, SOURCE[ch['no']])
    link = en_link if lang == 'en' else words.link
    # Перевод на языке, отличном от страницы, помечается `lang`: читалка и
    # переносы слов должны знать, что это английский.
    mark = tr if tr != lang else None
    home = L['home']

    out = ['---',
           'title: "%s"' % (L['title'] % (ch['no'], ch['name']))]
    if lang == 'en':
        out += ['lang: en']
    out += ['# Текст этих страниц попадает в поиск через ksh/ta/search-index.json:',
            '# он собирает строфу целиком и ставит на неё якорь. Указателю по сайту',
            '# нечего добавить, а текст в двух указателях — это он же дважды.',
            'search: false']
    if lang == 'en':
        # `built` говорит tools/check-i18n.py, что это не машинный перевод
        # русской страницы, а своя пара: сличать их построчно нечего.
        out += ['source: %s' % src, 'ru: /ksh/ta/ch%d/' % ch['no'],
                'built: tools/trika/build-ta.py']
    out += ['---', '']
    out.append('<p class="pv-crumbs nosearch" markdown="1">%s</p>' % ' · '.join(L['crumbs']))
    out.append('')
    out.append('# ' + L['head'] % (ch['no'], ch['name']))
    out.append('')
    n = len(ch['stanzas'])
    out.append('<p class="ta-meta nosearch" markdown="1">%d %s · %s · [%s](%s)</p>'
               % (n, L['word'](n), L['what'][tr], L['where'][tr], src))
    out.append('')

    pager = []
    pager.append('[← %s](%s)' % (
        (L['chapter'] % (prev['no'], prev['name'])) if prev else L['back'],
        ('%sch%d/' % (home, prev['no'])) if prev else home))
    if nxt:
        pager.append('[%s →](%sch%d/)' % (L['chapter'] % (nxt['no'], nxt['name']), home, nxt['no']))
    out.append('<p class="pv-pager nosearch" markdown="1">%s</p>' % ' · '.join(pager))
    out.append('')

    def frame(line):
        """Строка вне строф — открывающая или колофон — и её перевод."""
        out.append('<p class="ta-open pv-iast">%s</p>' % esc(line))
        out.append('')
        for t in ch.get('pre', {}).get(flat(line), []):
            out.append('<p class="ta-tr ta-open-tr"%s markdown="1">'
                       '<span class="ta-num"></span><span class="ta-body">%s</span></p>'
                       % (' lang="%s"' % mark if mark else '',
                          markup(t, link).replace('\n', '<br />\n')))
            out.append('')

    for line in [ch['opening']] + ch.get('extra', []):
        if line:
            frame(line)

    deva = ch.get('deva', {})
    at = {s: lines for _, s, lines in ch['stanzas']}
    groups = ch.get('tr') or [{'nums': [s], 'text': []} for _, s, _ in ch['stanzas']]
    for g in groups:
        for k in g['nums']:
            out.append(stanza_html(ch['no'], k, at[k], deva.get(k)))
            out.append('')
        for line in tr_html(ch['no'], g['nums'], g['text'], link, mark):
            out.append(line)
            out.append('')

    if ch['closing']:
        frame(ch['closing'])

    out.append('<p class="pv-pager nosearch" markdown="1">%s</p>' % ' · '.join(pager))
    out.append('')
    return '\n'.join(out)


def spaced(n):
    return '{:,}'.format(n).replace(',', ' ')


def index_page(chapters, lang='ru'):
    total = sum(len(ch['stanzas']) for ch in chapters)
    home = TEXT[lang]['home']
    rows = []
    for ch in chapters:
        tr = ch.get('tr_lang', lang)
        src = NODE % (tr, SOURCE[ch['no']])
        if lang == 'ru':
            what = 'деванагари, IAST, ' + ('русский' if tr == 'ru' else 'английский')
            there = 'русский' if tr == 'ru' else 'английский'
        else:
            what, there = 'Devanagari, IAST, English', 'English'
        rows.append('| [%d](%sch%d/) | [%s](%sch%d/) | %d | %s | [%s](%s) |'
                    % (ch['no'], home, ch['no'], ch['name'], home, ch['no'],
                       len(ch['stanzas']), what, there, src))

    done = [ch for ch in chapters if ch.get('tr_lang', lang) == lang]
    page = (PAGE if lang == 'ru' else EN_PAGE).replace('@ROWS@', '\n'.join(rows))
    page = page.replace('@RU@', spaced(sum(len(ch['stanzas']) for ch in done)))
    page = page.replace('@RUCH@', str(len(done)))
    return page.replace('@TOTAL@', spaced(total))


PAGE = """---
title: "Тантралока: санскрит и перевод целиком, с поиском по строфам"
---

<p class="pv-crumbs nosearch" markdown="1">[КШ](/ksh/) · [Словарь терминов](/ksh/ta/glossary/) · [Писания Трики](/ksh/scriptures/) · [Поиск по сайту](/search/) · [Тантралока у источника](https://www.sanskrit-trikashaivism.com/ru/node/581)</p>

# Тантралока

«Свет тантр» Абхинавагупты (ок. 950–1020) — свод всего учения Трики и самый
обширный труд традиции: **37 глав, @TOTAL@ строф**, больше половины всего
[собрания писаний](/ksh/scriptures/) по объёму.

Это местная копия — ради того, чтобы строфу можно было найти по любому слову,
сослаться на неё по номеру и прочитать текст без помех. При каждой строфе
стоят деванагари, транслитерация и перевод. Первые **@RUCH@ глав (@RU@ строф)** —
с русским переводом; у глав 17–37 перевод английский: по-русски их у автора
пока нет, а по-английски переведена вся «Тантралока».

Перевод и весь санскритский аппарат принадлежат **[Габриэлю
Pradīpaka](https://www.sanskrit-trikashaivism.com/)** и перенесены с его сайта
без изменений: ни строки перевода здесь не сделано нами. От каждой главы стоит
ссылка на неё же у источника. Тот же текст целиком по-английски —
[на английской странице](/en/ksh/ta/).

## Найти строфу

<p><input type="search" id="q" placeholder="например: anuttara, kaulika, mātṛkā" autocomplete="off" spellcheck="false" /></p>

<p id="status"></p>

<ul id="results"></ul>

<p class="ta-hint nosearch"><em>Ищет по всем @TOTAL@ строфам и по переводу при
них; находка ведёт прямо к строфе или к её переводу, а не в начало главы.
Искать можно и по-русски, и в транслитерации, и деванагари. Ни диакритика, ни
письменность не важны: «srngara» найдёт śṛṅgāra, «matrka» — mātṛkā, а
«шактипата» — śaktipāta. Несколько слов —
найдутся абзацы, где есть все они. То же самое находит и <a href="/search/">поиск
по сайту</a>, вместе со всем остальным.</em></p>

## Главы

| № | Глава | Строф | Что здесь | У источника |
|---:|---|---:|---|---|
@ROWS@

## Как читать эти страницы

При каждой строфе стоит <span class="pv-sa">деванагари</span>, под
ним *та же строфа в транслитерации IAST*, а следом — перевод. В переводе
санскритское слово стоит <ruby>подстрочником<rp> (</rp><rt>saṁskṛta</rt><rp>)</rp></ruby>
над своим русским (или английским), а не скобкой в строке: скобка через каждое второе слово рвала
фразу. Скобки при этом никуда не делись — они видны при копировании и в поиске.

Слово, у которого есть статья в **[словаре терминов](/ksh/ta/glossary/)**, —
ссылка туда; из словаря ссылки ведут обратно, прямо в те абзацы, где термин
разбирается гуще всего. Толкования в словаре написаны для этого сайта: перевод
здесь чужой, а объяснения — свои, и они за перевод не выдаются.

Перевод стоит не при каждой строфе, а при **группе**: сколько строф источник
свёл в один абзац, к стольким и относится его перевод. Чаще всего в группе одна
строфа, и тогда номер перевода совпадает с номером строфы над ним; у группы
номер показан диапазоном — «1.116–121».

## Откуда это

Транслитерация взята из собрания `Trika_Scriptures_IAST_transliteration` — оно
снято с «IAST only»-версий сайта
[sanskrit-trikashaivism.com](https://www.sanskrit-trikashaivism.com/en/node/696)
и содержит один санскрит. Деванагари, русский и английский перевод перенесены
со страниц того же сайта без изменений; их автор — **Габриэль Pradīpaka**.
Служебные пометки источника о ходе работы («Untranslated yet» над уже
переведённой строфой и подобные) не перенесены: это новости сайта, а не текст. Что в собрании
есть и чего нет по-русски — на странице [«Писания Трики»](/ksh/scriptures/).

В санскрит внесена одна правка, и она из тех, что видны только при сверке: у
15-й главы 444-я строфа подписана у источника «441», хотя 441-я стоит двумя
группами выше. Номер взят по месту. Всё остальное сошлось с собранием знак в
знак — 1403 группы из 1405, а две оставшиеся расходятся тем, что в собрании
вводная строка 3-й и 16-й глав приклеена к первой строфе; здесь она отделена.

Страницы собраны `tools/trika/build-ta.py` и правятся не руками, а им.

<style>
/* Тема подключается удалённо и точки расширения не имеет, поэтому страница
   одевает выдачу сама — так же, как это делает страница поиска по сайту. */
#q{padding:.45em .6em;width:100%;max-width:32em;font-size:1em}
#results{margin:1.2em 0;padding:0;list-style:none}
#results li{margin:0 0 1.2em}
#results .where{font-size:.85em;opacity:.75;margin-bottom:.15em}
#results .snippet{margin:0;padding:0}
#results mark{background:rgba(255,220,120,.35);color:inherit;padding:0 .1em;border-radius:2px}
</style>

<script src="/sitesearch/search.js"></script>
<script>
/* Тот же движок, что и у поиска по сайту, только указатель один — строфы
   «Тантралоки». Раздел в выдаче не повторяем: он тут у всех один.

   defer — карта слов весит не один мегабайт: 5849 строф санскрита плюс
   перевод при них. Тому, кто зашёл посмотреть оглавление, везти её
   незачем; она поедет с первым же запросом. */
SiteSearch.mount({
    input: 'q', status: 'status', results: 'results',
    showSection: false,
    sources: [{ url: '/ksh/ta/search-index.json', defer: true }],
});
</script>
"""


EN_PAGE = """---
title: "Tantrāloka: the Sanskrit and the translation in full, with search by stanza"
lang: en
ru: /ksh/ta/
built: tools/trika/build-ta.py
---

<p class="pv-crumbs nosearch" markdown="1">[Kashmir Shaivism](/en/ksh/) · [Glossary of terms](/en/ksh/ta/glossary/) · [Scriptures of Trika](/en/ksh/scriptures/) · [Site search](/en/search/) · [Tantrāloka at the source](https://www.sanskrit-trikashaivism.com/en/node/581)</p>

# Tantrāloka

"The Light of the Tantras" by Abhinavagupta (c. 950–1020) is a compendium of the
entire teaching of Trika and the most extensive work of the tradition: **37
chapters, @TOTAL@ stanzas**, more than half of the entire [collection of
scriptures](/en/ksh/scriptures/) by volume.

This is a local copy — so that a stanza can be found by any word, referred to by
its number, and read without distraction. All **@RUCH@ chapters (@RU@ stanzas)**
are here in full: Devanagari, transliteration and English translation with each
stanza.

The translation and the entire Sanskrit apparatus belong to **[Gabriel
Pradīpaka](https://www.sanskrit-trikashaivism.com/)** and have been carried over
from his website without changes: not a single line of the translation here has
been done by us. Each chapter links to the same chapter at the source. His
Russian translation of chapters 1–16 is on [the Russian page](/ksh/ta/).

## Find the stanza

<p><input type="search" id="q" placeholder="for example: anuttara, kaulika, mātṛkā" autocomplete="off" spellcheck="false" /></p>

<p id="status"></p>

<ul id="results"></ul>

<p class="ta-hint nosearch"><em>Searches through all @TOTAL@ stanzas and the
translation beside them; a hit leads directly to the stanza or its translation,
not to the beginning of the chapter. You can search in English, in
transliteration, and in Devanagari. Diacritics do not matter: "srngara" will find
śṛṅgāra, "matrka" — mātṛkā. Several words — paragraphs containing all of them
will be found. The same is also done by <a href="/en/search/">site search</a>,
along with everything else.</em></p>

## Chapters

| № | Chapter | Verses | What's here | At the source |
|---:|---|---:|---|---|
@ROWS@

## How to read these pages

Each stanza is given in <span class="pv-sa">Devanagari</span>, beneath it *the
same stanza in IAST transliteration*, and after that — the translation. In the
translation, the Sanskrit word is placed <ruby>above<rp> (</rp><rt>saṁskṛta</rt><rp>)</rp></ruby>
its English equivalent rather than in parentheses within the line: a
parenthesis after every second word tears the sentence apart. The parentheses
have not gone anywhere — they are there when you copy the text and in search.
Words in italics are the translator's own additions, made to complete the sense.

A word that has an article in the **[glossary of terms](/en/ksh/ta/glossary/)**
is a link there; from the glossary, links lead back to the paragraphs where the
term is discussed most fully. The explanations in the glossary are written for
this site: the translation here is someone else's, the explanations are our own,
and they are not presented as part of the translation.

The translation is not placed at every stanza, but at a **group**: however many
stanzas the source has combined into one paragraph, that many its translation
covers. Most often a group is a single stanza, and then the number of the
translation is the number of the stanza above it; for a group, the number is
shown as a range — "1.116–121".

## Where this comes from

The transliteration is taken from the collection
`Trika_Scriptures_IAST_transliteration` — it is based on the "IAST only"
versions of [sanskrit-trikashaivism.com](https://www.sanskrit-trikashaivism.com/en/node/696)
and contains only Sanskrit. The Devanagari and the English translation have been
carried over from the pages of the same site without changes; their author is
**Gabriel Pradīpaka**. Notes the source keeps about its own progress
("Untranslated yet" over a stanza already translated, and the like) are left
out: they are news of the site, not part of the text.

One correction has been made to the Sanskrit, of the kind visible only on
collation: in chapter 15, stanza 444 is labelled "441" at the source, although
441 stands two groups above. The number is taken by position.

The pages are built by `tools/trika/build-ta.py` and are edited by it, not by hand.

<style>
/* The theme is connected remotely and has no extension points, so the page
   dresses the results itself — just as the site search page does. */
#q{padding:.45em .6em;width:100%;max-width:32em;font-size:1em}
#results{margin:1.2em 0;padding:0;list-style:none}
#results li{margin:0 0 1.2em}
#results .where{font-size:.85em;opacity:.75;margin-bottom:.15em}
#results .snippet{margin:0;padding:0}
#results mark{background:rgba(255,220,120,.35);color:inherit;padding:0 .1em;border-radius:2px}
</style>

<script src="/sitesearch/search.js"></script>
<script>
/* The same engine as the site search, with one index — the stanzas of the
   Tantrāloka. The section is not repeated in the results: it is the same for all.

   defer — the word map weighs more than a megabyte: 5849 Sanskrit stanzas plus
   the translation beside them. Someone who came to look at the table of
   contents need not load it; it comes with the first query. */
SiteSearch.mount({
    input: 'q', status: 'status', results: 'results',
    showSection: false,
    sources: [{ url: '/ksh/ta/search-index.json', defer: true }],
});
</script>
"""


def write(path, body, check_only, changed):
    if check_only:
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
        if old != body:
            changed.append(os.path.relpath(path, ROOT))
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(body)


def prepare(src, lang):
    """Собрание + перевод на одном языке → главы, или список расхождений."""
    chapters = parse(read(src))
    bad = check(chapters)
    bad += merge(chapters, ta_ru.collect(lang=lang))
    return chapters, ['%s: %s' % (lang, b) for b in bad]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=SRC, help='файл собрания (.rtf или .txt)')
    ap.add_argument('--check', action='store_true',
                    help='сверить собранное с тем, что лежит, и ничего не писать')
    args = ap.parse_args()

    if not os.path.exists(args.src):
        raise SystemExit('нет файла собрания: %s\\nпуть задаётся --src' % args.src)

    # Два набора глав, а не один: сверка с источником правит главы на месте
    # (отделяет вводную строку, переразбивает деванагари), и у русской и у
    # английской страницы источника это своё.
    ru, bad = prepare(args.src, 'ru')
    en, bad_en = prepare(args.src, 'en')
    bad += bad_en
    if bad:
        for b in bad:
            print('разбор разошёлся:', b, file=sys.stderr)
        return 1
    for lang, ch, said, want in ta_ru.OFF:
        print('%s, глава %d: номер под строфой «%s», по месту «%s» — взято по месту'
              % (lang, ch, said, want))
    for x in sorted(set(odd)):
        print('строк не поровну (издания расходятся): %s' % x)
    for ch in ru + en:
        if ch.get('extra'):
            print('глава %d: вводная строка отделена от первой строфы: %s'
                  % (ch['no'], ch['extra'][0][:60]))

    # Главы, которых по-русски у автора нет, получают на русской странице его
    # английский — со своей разбивкой, деванагари и вводной строкой.
    for i, ch in enumerate(ru):
        if not ch.get('tr'):
            ru[i] = dict(en[i], tr_lang='en')

    # Подстрочник не должен менять текста абзаца: указатель поиска собирает
    # Jekyll, снимая теги, и строка обязана совпасть с прежней знак в знак.
    if verify((('%s, глава %d' % (lang, ch['no']), label(ch['no'], g['nums']), t)
               for lang, chs in (('ru', ru), ('en', en))
               for ch in chs for g in ch.get('tr', []) for t in g['text'])):
        return 1

    changed = []
    for lang, chs, out in (('ru', ru, OUT), ('en', en, EN_OUT)):
        write(os.path.join(out, 'index.md'), index_page(chs, lang), args.check, changed)
        for i, ch in enumerate(chs):
            write(os.path.join(out, 'ch%d' % ch['no'], 'index.md'),
                  chapter_page(ch, chs[i - 1] if i else None,
                               chs[i + 1] if i + 1 < len(chs) else None, lang),
                  args.check, changed)

    total = sum(len(ch['stanzas']) for ch in ru)
    by_ru = sum(len(ch['stanzas']) for ch in ru if ch.get('tr_lang', 'ru') == 'ru')
    if args.check:
        for c in changed:
            print('разошлось:', c)
        print('глав %d, строф %d (по-русски %d, по-английски все); расхождений %d'
              % (len(ru), total, by_ru, len(changed)))
        return 1 if changed else 0
    print('глав %d, строф %d (по-русски %d, по-английски все) — собрано в ksh/ta/ и en/ksh/ta/'
          % (len(ru), total, by_ru))
    return 0


if __name__ == '__main__':
    sys.exit(main())
