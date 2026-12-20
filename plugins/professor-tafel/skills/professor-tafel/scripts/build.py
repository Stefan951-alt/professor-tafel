#!/usr/bin/env python3
"""Build a professor lecture page (one self-contained HTML file) from a lecture JSON file.

Usage:
  python3 build.py LECTURE.json [OUTPUT.html]   validate and build (default output: LECTURE.html)
  python3 build.py --check LECTURE.json         validate only
  python3 build.py --ui-template                print the UI texts (German key -> English) to translate
  python3 build.py --player OUTPUT.html         build the player page: it plays a lecture that any AI wrote
                                                (pasted, opened as a file, or linked with ?lecture=URL)

The lecture format is described in references/lecture-format.md.
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / 'assets' / 'professor.html'
PLAYER_URL = 'https://stefan951-alt.github.io/professor-tafel/'
UI_EN = HERE.parent / 'assets' / 'ui-en.json'
PROMPT = HERE.parent / 'assets' / 'any-ai-prompt.md'
KINDS = ('heading', 'write', 'math', 'point', 'quiz')
LINE_KINDS = ('heading', 'write', 'math')
OP_KEYS = {'heading', 'write', 'math', 'point', 'quiz', 'say', 'id', 'color', 'answer', 'hint', 'solution', 'tolerance'}
COLORS = ('yellow', 'pink', 'blue')


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, where, msg):
        self.errors.append(f'{where}: {msg}')

    def warn(self, where, msg):
        self.warnings.append(f'{where}: {msg}')


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def check_text(rep, where, key, v, required=True):
    if v is None:
        if required:
            rep.err(where, f'"{key}" is missing')
        return False
    if not isinstance(v, str) or not v.strip():
        rep.err(where, f'"{key}" must be a non-empty string')
        return False
    return True


def check_say(rep, where, say):
    if say is None:
        return
    if not isinstance(say, str):
        rep.err(where, '"say" must be a string')
        return
    if '$' in say or '\\' in say:
        rep.warn(where, '"say" is spoken text: write formulas out in words, without $ or LaTeX')


def check_op(rep, where, op, ids, in_solution=False):
    """Validate one op. Returns the number of board lines it adds (solution lines included)."""
    if not isinstance(op, dict):
        rep.err(where, 'an op must be an object such as {"write": "...", "say": "..."}')
        return 0
    kinds = [k for k in KINDS if k in op]
    for k in op:
        if k not in OP_KEYS:
            rep.warn(where, f'unknown key "{k}" is ignored')
    if len(kinds) > 1:
        rep.err(where, f'one op can only be one of {", ".join(KINDS)}; found {", ".join(kinds)}')
        return 0
    check_say(rep, where, op.get('say'))
    if not kinds:
        if not isinstance(op.get('say'), str) or not op['say'].strip():
            rep.err(where, f'empty op: give one of {", ".join(KINDS)} or a "say"')
        return 0
    kind = kinds[0]
    if kind in LINE_KINDS:
        if not check_text(rep, where, kind, op[kind]):
            return 0
        text = op[kind]
        if 'color' in op and op['color'] not in COLORS:
            rep.warn(where, f'"color" should be one of {", ".join(COLORS)}')
        if 'id' in op:
            if not isinstance(op['id'], str) or not op['id'].strip():
                rep.err(where, '"id" must be a non-empty string')
            elif op['id'] in ids:
                rep.warn(where, f'id "{op["id"]}" is used twice in this chapter; pointing goes to the later line')
            else:
                ids.add(op['id'])
        if kind == 'math':
            if text.count('{') != text.count('}'):
                rep.warn(where, 'unbalanced { } in the formula')
            if text.strip().startswith('$'):
                rep.warn(where, '"math" is LaTeX without $ signs')
        else:
            if text.count('$') % 2:
                rep.warn(where, 'odd number of $ signs: inline math is written as $...$')
            visible = re.sub(r'\$[^$]*\$', 'xxxxx', text)
            if len(visible) > (48 if kind == 'heading' else 60):
                rep.warn(where, f'long board line ({len(visible)} characters): it will be shrunk to fit; consider splitting it')
        return 1
    if kind == 'point':
        if not isinstance(op['point'], str) or not op['point'].strip():
            rep.err(where, '"point" must be the id of a board line')
        elif op['point'] not in ids:
            rep.err(where, f'"point": no line with id "{op["point"]}" was written before in this chapter')
        return 0
    # quiz
    if in_solution:
        rep.err(where, 'a quiz cannot be inside a solution')
        return 0
    check_text(rep, where, 'quiz', op['quiz'])
    ans = op.get('answer')
    if is_num(ans):
        pass
    elif isinstance(ans, str):
        try:
            float(ans)
        except ValueError:
            rep.err(where, '"answer" must be a number (fractions as decimals, e.g. 0.125)')
    else:
        rep.err(where, '"answer" (a number) is missing')
    if not isinstance(op.get('hint'), str) or not op['hint'].strip():
        rep.warn(where, 'a quiz should have a "hint"')
    tol = op.get('tolerance')
    if tol is not None and (not is_num(tol) or tol < 0):
        rep.err(where, '"tolerance" must be a number >= 0')
    sol = op.get('solution', [])
    if not isinstance(sol, list):
        rep.err(where, '"solution" must be a list of ops')
        return 0
    if not sol:
        rep.warn(where, 'a quiz should have a "solution" (at least one board line with a "say")')
    lines = 0
    for k, s in enumerate(sol):
        lines += check_op(rep, f'{where} solution[{k}]', s, ids, in_solution=True)
    return lines


def validate(lec, ui_en):
    rep = Report()
    stats = {'chapters': 0, 'steps': 0, 'lines': 0, 'quizzes': 0, 'ms': 0}
    if not isinstance(lec, dict):
        rep.err('lecture', 'the file must contain one JSON object')
        return rep, stats
    check_text(rep, 'lecture', 'title', lec.get('title'))
    lang = lec.get('language', 'de')
    if not isinstance(lang, str) or not re.fullmatch(r'[a-zA-Z]{2,3}([-_][a-zA-Z0-9]{2,8})?', lang):
        rep.err('lecture', '"language" must be a language code such as "de", "en" or "es"')
        lang = 'de'
    for key in ('course', 'summary', 'description'):
        if key in lec and not isinstance(lec[key], str):
            rep.err('lecture', f'"{key}" must be a string')
    if not lec.get('summary'):
        rep.warn('lecture', 'no "summary": the tutor only sees the board lines; a short summary of the material makes its answers better')
    ui = lec.get('ui')
    if ui is not None:
        if not isinstance(ui, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in ui.items()):
            rep.err('lecture', '"ui" must map UI texts to translations (strings)')
        else:
            for k in ui:
                if k not in ui_en:
                    rep.warn('lecture', f'"ui" key not used by the page: {k!r}')
    base = lang.lower().split('-')[0].split('_')[0]
    if base not in ('de', 'en') and not ui:
        rep.warn('lecture', f'language "{lang}": the buttons stay in English unless you add a "ui" map (see build.py --ui-template)')
    chapters = lec.get('chapters')
    if not isinstance(chapters, list) or not chapters:
        rep.err('lecture', '"chapters" must be a non-empty list')
        return rep, stats
    for ci, ch in enumerate(chapters):
        cw = f'chapter {ci + 1}'
        if not isinstance(ch, dict):
            rep.err(cw, 'a chapter must be an object with "title" and "steps"')
            continue
        check_text(rep, cw, 'title', ch.get('title'))
        steps = ch.get('steps')
        if not isinstance(steps, list) or not steps:
            rep.err(cw, '"steps" must be a non-empty list')
            continue
        stats['chapters'] += 1
        stats['ms'] += 1900
        ids, lines = set(), 0
        for si, st in enumerate(steps):
            sw = f'{cw} step {si + 1}'
            ops = st if isinstance(st, list) else [st]
            if not ops:
                rep.err(sw, 'empty step')
                continue
            stats['steps'] += 1
            quizzes = [k for k, o in enumerate(ops) if isinstance(o, dict) and 'quiz' in o]
            if len(quizzes) > 1:
                rep.err(sw, 'only one quiz per step')
            elif quizzes and quizzes[0] != len(ops) - 1:
                rep.err(sw, 'the quiz must be the last op of its step (ops after it would run before the student answers)')
            ms = 600
            for oi, op in enumerate(ops):
                lines += check_op(rep, f'{sw} op {oi + 1}', op, ids)
                if isinstance(op, dict):
                    say = op.get('say') if isinstance(op.get('say'), str) else ''
                    q = op.get('quiz') if isinstance(op.get('quiz'), str) else ''
                    ms += max(len(say) * 62, 1800 if any(k in op for k in LINE_KINDS) else 0,
                              900 if 'point' in op else 0, len(q) * 62)
                    if 'quiz' in op:
                        stats['quizzes'] += 1
            stats['ms'] += ms
        stats['lines'] += lines
        if lines > 12:
            rep.warn(cw, f'{lines} board lines in one chapter: the writing gets small; split the chapter (about 9 lines fit well)')
    first = chapters[0] if isinstance(chapters[0], dict) else {}
    st0 = (first.get('steps') or [[]])[0]
    op0 = (st0 if isinstance(st0, list) else [st0]) or [{}]
    if not (isinstance(op0[0], dict) and isinstance(op0[0].get('say'), str) and op0[0]['say'].strip()):
        rep.warn('chapter 1 step 1', 'start with a greeting "say" that also tells the student they can interrupt any time')
    return rep, stats


def safe_json(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    return (s.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
            .replace('\u2028', '\\u2028').replace('\u2029', '\\u2029'))


def search_text(lec):
    if isinstance(lec.get('description'), str) and lec['description'].strip():
        text = lec['description'].strip()
    else:
        titles = ', '.join(c['title'] for c in lec['chapters'] if isinstance(c, dict) and isinstance(c.get('title'), str))
        lang = str(lec.get('language', 'de')).lower()
        if lang.startswith('de'):
            text = (f'Video-Vorlesung „{lec["title"]}“ mit einem gezeichneten Professor an der Kreidetafel: Er schreibt live an, '
                    f'zeigt mit dem Zeigestock und spricht mit Untertiteln. Man kann ihn jederzeit unterbrechen und nachfragen '
                    f'wie bei einem Online-Tutor. Kapitel: {titles}.')
        else:
            text = (f'Video lecture "{lec["title"]}" with a drawn professor at a chalkboard: the professor writes live, points '
                    f'with a stick and speaks with subtitles. You can interrupt at any time and ask questions, like with an '
                    f'online tutor. Chapters: {titles}.')
    if len(text) > 600:
        text = text[:597].rsplit(' ', 1)[0] + ' …'
    return text


def fill(template, values):
    # one pass, so text inside the lecture that looks like a placeholder is left alone
    return re.sub(r'\{\{(LANG|TITLE|SEARCH|LECTURE|UI_EN|PROMPT)\}\}', lambda m: values[m.group(1)], template)


def build(lec, template, ui_en):
    lang = str(lec.get('language', 'de')).replace('_', '-')
    return fill(template, {
        'LANG': html.escape(lang, quote=True),
        'TITLE': html.escape(lec['title'].strip(), quote=True),
        'SEARCH': html.escape(search_text(lec), quote=True),
        'LECTURE': safe_json(lec),
        'UI_EN': safe_json(ui_en),
        'PROMPT': safe_json(PROMPT.read_text(encoding='utf-8')),
    })


def build_player(template, ui_en):
    """The player page: no lecture inside; it loads one that any AI wrote."""
    return fill(template, {
        'LANG': 'de',
        'TITLE': 'Professor an der Tafel',
        'SEARCH': html.escape('Professor an der Tafel: ein gezeichneter Professor hält eine Video-Vorlesung an der '
                              'Kreidetafel, die jede KI schreiben kann (ChatGPT, Gemini, Claude …). Prompt kopieren, '
                              'Antwort einfügen, Vorlesung starten, und den Professor jederzeit unterbrechen und fragen.',
                              quote=True),
        'LECTURE': safe_json({'player': True}),
        'UI_EN': safe_json(ui_en),
        'PROMPT': safe_json(PROMPT.read_text(encoding='utf-8')),
    })


def read_template():
    """The page template, or None in a lean copy of the skill without it (chat apps)."""
    try:
        return TEMPLATE.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f'error: the page template {TEMPLATE.name} is not in this copy of the skill, so no page can be built here. '
              f'Give the user the lecture JSON instead and tell them to paste it into the player at {PLAYER_URL}')
        return None


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0 if argv else 2
    ui_en = json.loads(UI_EN.read_text(encoding='utf-8'))
    if argv[0] == '--ui-template':
        print(json.dumps(ui_en, ensure_ascii=False, indent=1))
        return 0
    if argv[0] == '--player':
        if len(argv) < 2:
            print(__doc__)
            return 2
        out = Path(argv[1])
        template = read_template()
        if template is None:
            return 1
        page = build_player(template, ui_en)
        out.write_text(page, encoding='utf-8')
        print(f'built player: {out} ({len(page.encode("utf-8")) // 1024} KB)')
        return 0
    check_only = argv[0] == '--check'
    if check_only:
        argv = argv[1:]
    if not argv:
        print(__doc__)
        return 2
    src = Path(argv[0])
    try:
        lec = json.loads(src.read_text(encoding='utf-8'))
    except FileNotFoundError:
        print(f'error: file not found: {src}')
        return 1
    except json.JSONDecodeError as e:
        print(f'error: {src} is not valid JSON: {e}')
        return 1
    rep, stats = validate(lec, ui_en)
    for w in rep.warnings:
        print('warning:', w)
    for e in rep.errors:
        print('error:', e)
    if rep.errors:
        print(f'{len(rep.errors)} error(s): nothing was built.')
        return 1
    def n(count, one, many):
        return f'{count} {one if count == 1 else many}'
    mins = max(1, round(stats['ms'] / 60000))
    print(f'ok: {n(stats["chapters"], "chapter", "chapters")}, {n(stats["steps"], "step", "steps")}, '
          f'{n(stats["lines"], "board line", "board lines")}, {n(stats["quizzes"], "quiz", "quizzes")}, '
          f'about {mins} min at normal speed')
    if check_only:
        return 0
    out = Path(argv[1]) if len(argv) > 1 else src.with_suffix('.html')
    template = read_template()
    if template is None:
        return 1
    page = build(lec, template, ui_en)
    out.write_text(page, encoding='utf-8')
    print(f'built: {out} ({len(page.encode("utf-8")) // 1024} KB)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
