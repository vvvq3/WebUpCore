# -*- coding: utf-8 -*-
"""Раунд 112: варианты СТИЛЯ сайта на нашей вёрстке (Hallmark restyle: тексты, цифры и компоновка — прежние).

    python3 tools/styles/build_styles.py <bundle_dir>        # bundle_dir — копия сайта от preview_bundle.py (на Pages — ghp)

Для каждого стиля берёт русские страницы из <bundle_dir> и кладёт копию в <bundle_dir>/styles/<slug>/, меняя только
«материал» — палитру, шрифты, скругления и тени — по темам навыка Hallmark (.claude/skills/hallmark/references/themes/):
  тёмные:  midnight (полночный синий, лазурный сигнал)    · console (графит, янтарь для действий, холодный синий для данных)
  светлые: cobalt   (холодная белая бумага, кобальт)       · coral   (тёплая серая бумага, коралл)
Действующий сайт (site/) не меняется: это только копии для показа. Шрифты тем без кириллицы заменены близкими с кириллицей.
"""
import os, re, sys, shutil, math

# ---------- цвет: oklch → hex ----------
def oklch(l, c, h):
    L = l / 100 if l > 1 else l
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l3, m3, s3 = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l3 - 3.3077115913 * m3 + 0.2309699292 * s3
    g = -1.2684380046 * l3 + 2.6097574011 * m3 - 0.3413193965 * s3
    bb = -0.0041960863 * l3 - 0.7034186147 * m3 + 1.7076147010 * s3
    def enc(x):
        x = max(0.0, min(1.0, x))
        x = 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
        return round(x * 255)
    return '#%02X%02X%02X' % (enc(r), enc(g), enc(bb))

def rgb(hexv):
    hexv = hexv.lstrip('#')
    return tuple(int(hexv[i:i + 2], 16) for i in (0, 2, 4))

# ---------- стили ----------
# Роли — цвета действующего сайта. Тёмная тема: фон #0D0C15, карточки #1A1925, подложки #12111C/#171620/#0B0A12,
# текст белый, акцент #63D5FF. Светлая (раунд 105): фон #F4F6FA, карточки #FFFFFF, подложки #F2F4F8/#EBEEF4/#F6F8FB,
# текст #0D0C15, акцент текста #0A6F9C, заливки акцента #63D5FF, Grade #1FA8E0.
STYLES = {
    'midnight': dict(
        name='Midnight', mode='dark', theme='midnight',
        paper=oklch(13, .045, 264), deep=oklch(11, .04, 264), surf=oklch(16, .05, 264), surf2=oklch(17.5, .052, 264), card=oklch(19.5, .055, 264),
        ink=oklch(95, .016, 250), accent_bg=oklch(80, .11, 230), accent=oklch(80, .11, 230), ok=oklch(80, .14, 150), bad=oklch(72, .15, 22),
        fonts=('Golos Text', 'Golos Text', 'IBM Plex Mono'), head_font='Unbounded', head_zoom=.8, gf='family=Unbounded:wght@300;400;500&family=Golos+Text:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500',
        dw=300, tr='-0.02em', radius=(0, 0), shadow=None, btn_bg=None, btn_ink=None,
        note='Полночный синий до краёв, холодный белый текст, широкий Unbounded (вместо Mona Sans Expanded — у неё нет кириллицы) над Golos Text, квадратные плоскости, один лазурный сигнал.'),
    'console': dict(
        name='Console', mode='dark', theme='console',
        paper=oklch(17, .008, 250), deep=oklch(13.5, .007, 250), surf=oklch(19, .009, 250), surf2=oklch(20, .009, 250), card=oklch(21.5, .009, 250),
        ink=oklch(95, .005, 250), accent_bg=oklch(82, .15, 80), accent=oklch(77, .12, 245), ok=oklch(76, .15, 150), bad=oklch(70, .17, 25),
        fonts=('Geist', 'Geist', 'Geist Mono'), gf='family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500',
        dw=500, tr='-0.03em', radius=(10, 6), shadow=None, btn_bg=None, btn_ink=None,
        note='Графит в трёх ступенях, бледный текст, тонкие панели, Geist 500 (вместо Host Grotesk) и Geist Mono для измеренного; янтарь — для действий, холодный синий — для данных.'),
    'cobalt': dict(
        name='Cobalt', mode='light', theme='cobalt',
        paper=oklch(98.6, .005, 250), card=oklch(99.6, .003, 250), surf=oklch(96.2, .008, 252), surf2=oklch(93, .011, 252), surf3=oklch(97.4, .006, 251),
        ink=oklch(21, .028, 262), accent=oklch(50, .19, 258), accent_hover=oklch(43, .2, 262), accent_bg=oklch(80, .11, 254),
        ok=oklch(48, .13, 150), bad=oklch(50, .17, 27),
        fonts=('Wix Madefor Display', 'IBM Plex Sans', 'JetBrains Mono'), gf='family=Wix+Madefor+Display:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500',
        dw=600, tr='-0.028em', radius=(8, 999), btn_bg=oklch(50, .19, 258), btn_ink='#FFFFFF', shadow='0 1px 2px rgba(23,32,52,.06), 0 0 0 1px rgba(23,32,52,.06)',
        note='Холодная почти белая бумага, сине-серый текст и волосяные линии, Wix Madefor Display (вместо Familjen Grotesk) над IBM Plex Sans, один электрический кобальт.'),
    'coral': dict(
        name='Coral', mode='light', theme='coral',
        paper=oklch(97, .006, 55), card=oklch(98.8, .0045, 80), surf=oklch(94.5, .007, 55), surf2=oklch(91.5, .009, 55), surf3=oklch(95.8, .006, 60),
        ink=oklch(21, .012, 38), accent=oklch(50, .15, 33), accent_hover=oklch(44, .14, 33), accent_bg=oklch(80, .1, 35),
        ok=oklch(47, .12, 150), bad=oklch(50, .16, 27),
        fonts=('Manrope', 'Manrope', 'Geist Mono'), gf='family=Manrope:wght@400;500;600;700&family=Geist+Mono:wght@400;500',
        dw=600, tr='-0.03em', radius=(8, 999), btn_bg=oklch(21, .012, 38), btn_ink=oklch(98.8, .0045, 80),
        shadow='inset 0 1px 0 rgba(255,255,255,.9), 0 0 0 .5px rgba(80,62,50,.22), 0 1px 0 rgba(80,62,50,.12), 6px 5px 10px -6px rgba(80,62,50,.3)',
        note='Тёплая серая бумага, тёплый угольный текст, «хлопковые» карточки с тиснением, Manrope (вместо General Sans) и Geist Mono для цифр, коралл как единственный сигнал.'),
}

def color_map(st):
    """Исходный цвет (верхний регистр, без #) → (цвет для фона, цвет для остального)."""
    if st['mode'] == 'dark':
        m = {
            '0D0C15': (st['paper'], st['paper']), '0B0A12': (st['deep'], st['deep']), '12111C': (st['surf'], st['surf']),
            '171620': (st['surf2'], st['surf2']), '1A1925': (st['card'], st['card']),
            'FFFFFF': ('#FFFFFF', st['ink']), 'FFF': ('#FFFFFF', st['ink']),
            '63D5FF': (st['accent_bg'], st['accent']), 'A8E8FF': (st['accent'], st['accent']), '7FDB7A': (st['ok'], st['ok']), '53C04D': (st['ok'], st['ok']),
            'F08A8A': (st['bad'], st['bad']), 'E86565': (st['bad'], st['bad']),
        }
        rgba = {(255, 255, 255): rgb(st['ink']), (99, 213, 255): None, (13, 12, 21): rgb(st['paper'])}
    else:
        m = {
            'F4F6FA': (st['paper'], st['paper']), 'FFFFFF': (st['card'], st['card']), 'FFF': (st['card'], st['card']),
            'F2F4F8': (st['surf'], st['surf']), 'EBEEF4': (st['surf2'], st['surf2']), 'F6F8FB': (st['surf3'], st['surf3']),
            '0D0C15': (st['ink'], st['ink']), '0A6F9C': (st['accent'], st['accent']), '075A80': (st['accent_hover'], st['accent_hover']),
            '63D5FF': (st['accent_bg'], st['accent']), 'A8E8FF': (st['accent_hover'], st['accent_hover']), '1FA8E0': (st['accent'], st['accent']),
            '1D7A2C': (st['ok'], st['ok']), 'C0392B': (st['bad'], st['bad']), 'A93226': (st['bad'], st['bad']),
        }
        rgba = {(13, 12, 21): rgb(st['ink']), (99, 213, 255): None, (10, 111, 156): rgb(st['accent'])}
    return m, rgba

COLOR = re.compile(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b|rgba?\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*(?:,\s*[\d.]+\s*)?\)')

def make_sub(st):
    m, rgba = color_map(st)
    acc_bg, acc = rgb(st['accent_bg']), rgb(st['accent'])
    def sub(tok, bg):
        if tok.startswith('#'):
            h = tok[1:].upper()
            alpha = ''
            if len(h) == 8:
                h, alpha = h[:6], h[6:]
            if h in m:
                return m[h][0 if bg else 1] + alpha
            return tok
        nums = re.findall(r'[\d.]+', tok)
        key = tuple(int(x) for x in nums[:3])
        if key not in rgba:
            return tok
        tgt = rgba[key] or (acc_bg if bg else acc)
        a = nums[3] if len(nums) > 3 else '1'
        return 'rgba(%d,%d,%d,%s)' % (tgt[0], tgt[1], tgt[2], a)
    return sub

DECL = re.compile(r'(--[\w-]+|[a-zA-Z-]+)(\s*:\s*)([^;{}"<>]+)')

def radius_val(v, st):
    card, pill = st['radius']
    def one(mm):
        n = float(mm.group(1))
        if n >= 999:
            return '%dpx' % pill
        if n >= 16:
            return '%dpx' % card
        if n > 6:
            return '%dpx' % min(card, pill if pill < 999 else card)
        return '%dpx' % min(n, card) if card else '0px'
    if '%' in v:
        return v
    return re.sub(r'(\d+(?:\.\d+)?)px', one, v)

def restyle_decls(text, st, sub, fonts_done):
    disp = st['fonts'][0]
    def d(mm):
        prop, sep, val = mm.group(1), mm.group(2), mm.group(3)
        p = prop.lower()
        bg = p.startswith('background') or p.startswith('--lt-b-')
        val = COLOR.sub(lambda c: sub(c.group(0), bg), val)
        if p.endswith('radius'):
            val = radius_val(val, st)
        return prop + sep + val
    return DECL.sub(d, text)

FONT_NAMES = [("'Bricolage Grotesque Variable'", 0), ('Bricolage Grotesque Variable', 0), ("'Onest Variable'", 1), ('Onest Variable', 1),
              ("'JetBrains Mono Variable'", 2), ('JetBrains Mono Variable', 2)]

def fonts(text, st):
    for name, i in FONT_NAMES:
        text = text.replace(name, "'%s'" % st['fonts'][i])
    return text

def extra_css(st):
    css = [
        '.uc-theme,.uc-theme-m{display:none!important}',  # переключатель темы в показе стилей не нужен
        '::selection{background:%s;color:%s}' % (st['accent_bg'], st['ink'] if st['mode'] == 'light' else st['paper']),
        # заголовки — голос темы: вес и трекинг дисплейного шрифта
        'h1,h2,h3{font-weight:%d!important;letter-spacing:%s!important}' % (st['dw'], st['tr']),
    ]
    if st.get('head_font'):  # Midnight: широкий светлый Unbounded только в заголовках (меньше кегль — он шире)
        css.append("h1,h2{font-family:'%s',sans-serif!important;zoom:%s}" % (st['head_font'], st['head_zoom']))
    if st['mode'] == 'light':
        css.append('html[data-theme="light"] .uc-hlogo [fill="#63D5FF"]{fill:#1FA8E0!important}')  # логотип — фирменный, как в светлой теме сайта
        if st.get('shadow'):
            css.append('[style*="--lt-b-1a1925"]{box-shadow:%s}' % st['shadow'])
    if st['radius'][0] == 0:
        css.append('img{border-radius:0!important}')
    return '\n'.join(css)

BTN_BG = re.compile(r'(background(?:-color)?\s*:\s*)#63D5FF(?![0-9a-fA-F])', re.I)  # только сплошная заливка, не #63D5FF14
BTN_INK = re.compile(r'((?:^|;)\s*color\s*:\s*)(#0D0C15|var\([^)]*\))', re.I)

def button(style, st):
    """Кнопка с заливкой акцентом: в светлых темах — заливка и текст кнопки темы (Cobalt — кобальт и белый, Coral — уголь и хлопок)."""
    if not st.get('btn_bg') or not BTN_BG.search(style):
        return style
    style = BTN_BG.sub(lambda mm: mm.group(1) + st['btn_bg'], style)
    return BTN_INK.sub(lambda mm: mm.group(1) + st['btn_ink'], style)

def transform(html, st, sub):
    # 1) не трогаем логотип в шапке и @font-face (имена файлов шрифтов)
    keep = []
    def stash(mm):
        keep.append(mm.group(0)); return '\x00%d\x00' % (len(keep) - 1)
    html = re.sub(r'<svg class="uc-hlogo".*?</svg>', stash, html, flags=re.S)
    html = re.sub(r'@font-face\{[^}]*\}', stash, html)
    # 2) скрипт выбора темы из localStorage — убираем; светлым стилям — светлая тема сразу
    html = re.sub(r"<script>\(function\(\)\{try\{if\(localStorage\.getItem\('uc-theme'\).*?</script>", '', html, flags=re.S)
    if st['mode'] == 'light':
        html = html.replace('<html lang="ru"', '<html lang="ru" data-theme="light"', 1)
        html = html.replace('<meta name="color-scheme" content="dark">', '<meta name="color-scheme" content="light">')
    # 3) кнопки с акцентной заливкой (a/button и CSS-правила *btn*) — заливка кнопки темы
    html = re.sub(r'(<(?:a|button)\b[^>]*?\sstyle=")([^"]*)(")', lambda mm: mm.group(1) + button(mm.group(2), st) + mm.group(3), html)
    html = re.sub(r'([^{}]*btn[^{}]*\{)([^{}]*)(\})', lambda mm: mm.group(1) + button(mm.group(2), st) + mm.group(3), html)
    # 4) цвета и скругления: в style="…" и <style>…</style> — по свойствам (фон / остальное)
    html = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda mm: mm.group(1) + restyle_decls(mm.group(2), st, sub, None) + mm.group(3), html, flags=re.S)
    html = re.sub(r'(\sstyle=")([^"]*)(")', lambda mm: mm.group(1) + restyle_decls(mm.group(2), st, sub, None) + mm.group(3), html)
    # SVG-атрибуты — только в тёмных стилях (в светлых их перекрашивают правила светлой темы по значению атрибута)
    if st['mode'] == 'dark':
        html = re.sub(r'(\s(?:fill|stroke|stop-color|color)=")([^"]+)(")', lambda mm: mm.group(1) + COLOR.sub(lambda c: sub(c.group(0), False), mm.group(2)) + mm.group(3), html)
    else:  # в светлых — только фирменный голубой в иконках, графиках и фоновом шевроне → акцент темы
        html = re.sub(r'(\s(?:fill|stroke|stop-color)=")(#63D5FF|#1FA8E0)(")', lambda mm: mm.group(1) + st['accent'] + mm.group(3), html, flags=re.I)
    html = re.sub(r'(<meta name="theme-color" content=")[^"]*', lambda mm: mm.group(1) + st['paper'], html)
    # 5) шрифты темы
    html = fonts(html, st)
    html = re.sub(r'\x00(\d+)\x00', lambda mm: keep[int(mm.group(1))], html)
    head = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?%s&display=swap">'
            '<style id="uc-style-%s">%s</style>' % (st['gf'], st['theme'], extra_css(st)))
    return html.replace('</head>', head + '</head>', 1)

SKIP_TOP = {'en', 'decks', 'hallmark', 'styles', 'og'}

def main(bundle):
    out_root = os.path.join(bundle, 'styles')
    if os.path.exists(out_root):
        shutil.rmtree(out_root)
    for slug, st in STYLES.items():
        out = os.path.join(out_root, slug)
        sub = make_sub(st)
        n = 0
        for d, dirs, files in os.walk(bundle):
            rel = os.path.relpath(d, bundle)
            top = rel.split(os.sep)[0]
            if top in SKIP_TOP:
                dirs[:] = []
                continue
            for f in files:
                src = os.path.join(d, f)
                dst = os.path.join(out, os.path.relpath(src, bundle))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if f.endswith('.html'):
                    open(dst, 'w').write(transform(open(src).read(), st, sub))
                    n += 1
                else:
                    shutil.copy(src, dst)
        print(slug, n, 'страниц')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'ghp')
