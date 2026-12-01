# -*- coding: utf-8 -*-
"""Раунд 114: три варианта ГЛАВНОЙ по образцам, которые выбрал владелец (на нашей главной — те же тексты, цифры, шапка, подвал):

  home_linear()  — «как Linear»: крупный заголовок слева, под ним широкий слайдер экранов, утверждение в два тона,
                   4 тезиса колонками, продукты лентой (название слева / текст справа / большой экран / возможности),
                   модель 160 → 80, экономика, подключение, спокойный финал. Без 4 больших цифр.
  home_slides()  — слайды экранов на весь первый экран (затемнены), наш текст и кнопки — поверх; дальше — наша главная.
  home_datadog() — «как Datadog»: заголовок по центру, наклонённый экран под ним, полоса цифр, полосы «картинка | текст»,
                   продукты аккордеоном с экраном справа, подключение, финал.

Страницы показа: /v/linear/, /v/slides/, /v/datadog/ (noindex, без sitemap). Подключение — RU_EXTRA в export_web.py.
Если владелец выберет вариант, его функция становится главной (RU_OVERRIDES['home']), а показ убирается.
"""
import build_pages as bp
from build_pages import e, MONO, DEMO, MAIL, REG, ACC, PLATFORM_V2, SCREENS

W = 'max-width: 1280px; margin: 0 auto; padding-left: 32px; padding-right: 32px;'
DIM = 'rgba(255,255,255,0.74)'
SHOT = {'grade': '01-level', 'ai': '14-company', 'projects': '10-project', 'mentor': '05-quality'}
SHOT_CAP = {k: next(f'{t} — {c}' for kk, t, c, f in SCREENS if f.startswith(v)) for k, v in SHOT.items()}
H1 = 'Цифровой тимлид [[автоматически оценивает эффективность]] вашей разработки'
SUB = 'Математическая модель переводит код в реальные человеко-часы и рубли, без тайм-трекеров и отчётов.'
STATS = [('96%', 'совпадение с оценкой Senior'), ('1500+', 'разработчиков проанализировано'),
         ('+14%', 'рост выработки команды за первые 3 месяца'), ('≈780 тыс. ₽', 'экономии в год на каждого разработчика')]
PILOT_H = 'Проведите бесплатный пилот на 2–3 репозиториях'
PILOT_P = 'Покажем реальную трудоёмкость проектов и окупаемость ИИ по истории вашего кода за последние 6 месяцев.'

def btn_demo(primary=True):
    return bp.btn('Провести демо', DEMO, primary)

def btn_stand(primary=False):
    a = bp.btn('Посмотреть демо-стенд', REG, primary)
    return a.replace('<a ', '<a target="_blank" rel="noopener" ', 1)

def shot(name, alt, extra=''):
    return ('<img src="/img/screens/v2/%s.webp" alt="%s" loading="lazy" decoding="async" width="1280" height="640" '
            'style="display: block; width: 100%%; height: auto; %s">' % (name, e(alt), extra))

def results():
    return bp.results_v6(2, head=('ЭКОНОМИЧЕСКИЙ ЭФФЕКТ', 'Окупаемость платформы на команде из 100 инженеров'), banner_on=False,
                         tiles_data=[('до +30%', 'рост фактической выработки за счёт прозрачности'), ('−20%', 'time-to-market: потери в процессах становятся видны'),
                                     ('2,5 ставки', 'тимлидов на 100 инженеров освобождается от рутинного ревью')],
                         foot='База консервативного расчёта: 100 разработчиков при минимальной базовой ставке 250 тыс. ₽/мес (ФОТ 25 млн ₽/мес) и ставке тимлида 400 тыс. ₽/мес. '
                              'При корпоративном ФОТ 400–600 тыс. ₽/мес на инженера экономический эффект увеличивается в 1,6–2,4 раза.')

def core_only():
    """Блок «Как работает математическая модель» (160 → 80) без 4 карточек-тезисов (в Linear-варианте они стоят выше колонками)."""
    out = bp.core_v2()
    i = out.rfind('<div class="g4" style="margin-top: 16px;">')
    return out[:i] + '</section>' if i > 0 else out

def contacts_row(center=False):
    items = [('Телефон', bp.TEL[0], bp.TEL[1]), ('Telegram', bp.TG[0], bp.TG[1]), ('Почта', 'office@dex-it.ru', MAIL)]
    cells = ''.join('<a href="%s" style="display: inline-flex; flex-direction: column; gap: 2px; color: #FFFFFF; text-decoration: none; min-width: 0;">'
                    '<span style="font-size: 13px; color: rgba(255,255,255,0.62);">%s</span><b style="font-size: 18px; font-weight: 600; white-space: nowrap;">%s</b></a>' % (h, c, e(t)) for c, t, h in items)
    return '<div style="display: flex; flex-wrap: wrap; gap: 16px 48px; %s">%s</div>' % ('justify-content: center;' if center else '', cells)

def final_center(glow=True):
    """Спокойный финал по центру (как у Linear / Datadog): заголовок, абзац, две кнопки, контакты."""
    bg = ('background: radial-gradient(60% 80% at 50% 100%, rgba(99,213,255,0.16), rgba(99,213,255,0) 70%);' if glow else '')
    return ('<section id="contacts" style="border-top: 1px solid rgba(255,255,255,0.08); %s">'
            '<div style="%s padding-top: clamp(80px, 10vw, 140px); padding-bottom: clamp(72px, 9vw, 120px); text-align: center; display: flex; flex-direction: column; align-items: center; gap: 24px;">'
            '<h2 style="margin: 0; font-size: clamp(34px, 4.6vw, 64px); line-height: 1.04; letter-spacing: -0.035em; font-weight: 800; max-width: 900px;">%s</h2>'
            '<p style="margin: 0; font-size: 19px; line-height: 1.55; color: %s; max-width: 640px;">%s</p>'
            '<div class="uc-btns" style="justify-content: center;">%s%s</div>'
            '<div style="margin-top: 24px;">%s</div></div></section>') % (
        bg, W, e(PILOT_H), DIM, e(PILOT_P), bp.btn('Заказать бесплатный пилот', MAIL), btn_stand(), contacts_row(center=True))

def products_ref():
    return {p[0]: p for p in PLATFORM_V2}

def prod_title(key):
    return bp.mod_name(key, products_ref()[key][1], 'clamp(34px, 4vw, 56px)')

def more(key):
    p = products_ref()[key]
    return ('<a href="/%s/" style="display: inline-flex; align-items: center; min-height: 44px; font-weight: 600; text-decoration: none; color: %s;">%s</a>'
            % (key, ACC[key][1], e(p[8])))

CSS = '''<style>
.hv-sec{border-top:1px solid rgba(255,255,255,0.08)}
.hv-split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px 64px;align-items:start}
.hv-cols4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.hv-cols4>div{padding:28px 28px 8px;border-left:1px solid rgba(255,255,255,0.08)}
.hv-cols4>div:first-child{border-left:0;padding-left:0}
.hv-feat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px 64px}
.hv-feat ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 32px}
.hv-shot{position:relative;border-radius:20px;overflow:hidden;border:1px solid rgba(255,255,255,0.1);background:#FFFFFF;box-shadow:0 40px 120px rgba(0,0,0,0.5)}
.hv-hero-full{position:relative;min-height:calc(100svh - 88px);display:flex;align-items:flex-end;overflow:hidden;background:#0D0C15}
.hv-hero-full [data-slider]{position:absolute;inset:0}
.hv-band{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:520px}
.hv-band__img{position:relative;display:flex;align-items:center;justify-content:center;padding:clamp(32px,5vw,72px);overflow:hidden}
.hv-band__txt{display:flex;flex-direction:column;justify-content:center;gap:20px;padding:clamp(32px,6vw,96px)}
.hv-acc{position:relative;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:start}
.hv-acc details{border-top:1px solid rgba(255,255,255,0.14)}
.hv-acc details:last-of-type{border-bottom:1px solid rgba(255,255,255,0.14)}
.hv-acc summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px;padding:12px 0;font-size:22px;font-weight:700;letter-spacing:-0.01em}
.hv-acc summary::-webkit-details-marker{display:none}
.hv-acc summary::after{content:'';flex:0 0 auto;width:10px;height:10px;border-right:2px solid rgba(255,255,255,0.6);border-bottom:2px solid rgba(255,255,255,0.6);transform:rotate(45deg) translateY(-3px);transition:transform .2s}
.hv-acc details[open] summary::after{transform:rotate(-135deg) translateY(-3px)}
.hv-acc summary:focus-visible{outline:2px solid #63D5FF;outline-offset:4px;border-radius:6px}
.hv-acc__img{position:absolute;top:0;right:0;width:calc(58.33% - 20px)}
.hv-acc details:not([open]) .hv-acc__img{display:none}
.hv-tilt{perspective:2400px}
.hv-col-btns .uc-btns{grid-auto-flow:row;width:100%}
.hv-flex-btns{display:flex!important;flex-wrap:wrap;gap:12px}
.hv-tilt>div{transform:rotateX(24deg) rotateZ(-5deg) scale(.96);transform-origin:50% 0}
@media (max-width:900px){
 .hv-split,.hv-feat,.hv-band,.hv-acc{grid-template-columns:minmax(0,1fr)}
 .hv-feat ul{grid-template-columns:minmax(0,1fr)}
 .hv-cols4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .hv-cols4>div{border-left:0;padding-left:0;border-top:1px solid rgba(255,255,255,0.08)}
 .hv-band--rev .hv-band__img{order:2}
 .hv-acc__img{position:static;width:auto;margin:8px 0 20px}
 .hv-tilt>div{transform:none}
 .hv-hero-full{min-height:auto}
}
@media (max-width:560px){.hv-cols4{grid-template-columns:minmax(0,1fr)}}
</style>'''

# ======================================================================= 1. как Linear
def home_linear():
    hdr = bp.header_v2(None)
    hero = ('<section id="top" style="%s padding-top: clamp(40px, 5vw, 72px); padding-bottom: 48px;">'
            '<h1 style="margin: 0; font-size: clamp(36px, 4.3vw, 62px); line-height: 1.04; letter-spacing: -0.04em; font-weight: 800; max-width: 1040px;">%s</h1>'
            '<div style="margin-top: 24px; display: flex; flex-wrap: wrap; gap: 24px 48px; align-items: flex-end; justify-content: space-between;">'
            '<p style="margin: 0; font-size: clamp(17px, 1.4vw, 21px); line-height: 1.55; color: %s; max-width: 620px;">%s</p>'
            '<div class="uc-btns uc-btns--hero2">%s%s</div></div></section>') % (W, e(H1), DIM, e(SUB), btn_demo(), btn_stand())
    slider = ('<section aria-label="Экраны UpCore" style="position: relative; %s padding-bottom: clamp(80px, 9vw, 128px);">'
              '<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 40px; height: 60%%; background: radial-gradient(50%% 60%% at 50%% 100%%, rgba(99,213,255,0.18), rgba(99,213,255,0) 70%%); pointer-events: none;"></div>'
              '%s</section>') % (W, bp.slider_web())
    statement = ('<section class="hv-sec"><div style="%s padding-top: clamp(80px, 9vw, 128px); padding-bottom: 72px;">'
                 '<p style="margin: 0; font-size: clamp(26px, 3vw, 42px); line-height: 1.22; letter-spacing: -0.025em; font-weight: 700; max-width: 1080px;">'
                 'Одна платформа — четыре задачи C-Level. <span style="color: rgba(255,255,255,0.5);">Один read-only коннект к Git закрывает контроль грейдов, ROI от ИИ, бюджетов и код-ревью. '
                 'Считаем инженерную ценность кода, а не строки и часы за экраном.</span></p>'
                 '<div class="hv-cols4" style="margin-top: clamp(56px, 6vw, 88px);">%s</div></div></section>') % (W, ''.join(
        '<div><div style="%s font-size: 13px; color: rgba(255,255,255,0.5); margin-bottom: 40px;">0%d</div>'
        '<div style="font-size: 19px; font-weight: 700; line-height: 1.25; margin-bottom: 10px;%s">%s</div>'
        '<div style="font-size: 16px; line-height: 1.55; color: %s;">%s</div></div>' % (MONO, i + 1, ' color: #63D5FF;' if a in ('Фильтрация 100% шума', 'Математика вместо ИИ') else '', e(a), DIM, e(b))
        for i, (a, b) in enumerate(bp.CORE_V2_CARDS)))
    prods = []
    for key, mod, num, roles, t, fact, lis, q, more_t in PLATFORM_V2:
        line, txt = ACC[key]
        items = ''.join('<li style="font-size: 16px; line-height: 1.5; color: %s;"><b style="color: #FFFFFF; font-weight: 600;">%s</b> %s</li>' % (DIM, e(a), e(b)) for a, b in lis)
        prods.append(
            '<section class="hv-sec" id="%s"><div style="%s padding-top: clamp(72px, 8vw, 120px); padding-bottom: clamp(72px, 8vw, 112px);">'
            '<div class="hv-split">'
            '<div style="min-width: 0; display: flex; flex-direction: column; gap: 14px;">%s'
            '<h3 style="margin: 0; font-size: clamp(22px, 2vw, 28px); line-height: 1.2; letter-spacing: -0.015em; font-weight: 700;">%s</h3></div>'
            '<div style="min-width: 0; display: flex; flex-direction: column; gap: 14px;">'
            '<p style="margin: 0; font-size: clamp(18px, 1.5vw, 21px); line-height: 1.5; color: rgba(255,255,255,0.86);">%s</p>'
            '<p style="margin: 0; font-size: 16px; color: rgba(255,255,255,0.6);">%s · %s</p><div>%s</div></div></div>'
            '<div class="hv-shot" style="margin-top: clamp(40px, 5vw, 64px); border-color: %s55;">%s</div>'
            '<div class="hv-feat" style="margin-top: 32px; padding-top: 24px; border-top: 1px solid rgba(255,255,255,0.08);">'
            '<div style="font-size: 15px; color: rgba(255,255,255,0.55);">Возможности</div>'
            '<ul style="margin: 0; padding: 0; list-style: none;">%s</ul></div></div></section>' % (
                'p-' + key, W, prod_title(key), e(t), e(fact), e(q), e(roles), more(key), line, shot(SHOT[key], SHOT_CAP[key]), items))
    core = '<div class="hv-sec" style="padding-top: clamp(72px, 8vw, 112px);">%s</div>' % core_only()
    body = [CSS, hdr, hero, slider, statement] + prods + [core, '<div class="hv-sec" style="padding-top: 96px;">%s</div>' % results(),
                                                          '<div class="hv-sec" style="padding-top: 96px;">%s</div>' % bp.saas_v2(), final_center(), bp.footer()]
    return bp.page('UpCore — главная (Linear)', '\n'.join(body), 6000, name='Home-linear')

# ======================================================================= 2. слайды на весь первый экран
OV_LEFT = ['linear-gradient(90deg, rgba(13,12,21,0.94) 0%, rgba(13,12,21,0.86) 42%, rgba(13,12,21,0.55) 75%, rgba(13,12,21,0.45) 100%)',
           'linear-gradient(180deg, rgba(13,12,21,0.55) 0%, rgba(13,12,21,0) 22%, rgba(13,12,21,0) 60%, rgba(13,12,21,0.95) 100%)']

def bg_slider(overlays=None, label='right: 24px; top: 20px;'):
    """Слайдер на весь первый экран: те же 14 экранов и та же смена полосой (site.ts, [data-slider]), картинки во весь блок.
    overlays — слои затемнения (CSS background), label — место подписи «upcore://screens / … 01 / 14»."""
    ov = ''.join('<div style="position: absolute; inset: 0; z-index: 4; background: %s;"></div>' % o.replace('%', '%%') for o in (overlays or OV_LEFT))
    imgs = ''.join('<img %s="/img/screens/v2/%s" alt="" %sdecoding="async" width="1280" height="640" data-slide="%d" '
                   'style="position: absolute; inset: 0; width: 100%%; height: 100%%; object-fit: cover; object-position: top left; display: block;%s">'
                   % ('src' if n == 0 else 'data-src', f.replace('.png', '.webp'), 'fetchpriority="high" ' if n == 0 else '', n, '' if n == 0 else ' visibility: hidden;')
                   for n, (k, t, c, f) in enumerate(SCREENS))
    meta = ' '.join('data-k%d="%s"' % (n, e(k)) for n, (k, t, c, f) in enumerate(SCREENS))
    return ('<div data-slider %s aria-hidden="true">%s'
            '<div class="uc-scan" style="position: absolute; left: 0; right: 0; height: 2px; background: #63D5FF; box-shadow: 0 0 18px 4px rgba(99,213,255,0.6);"></div>'
            + ov +
            '<div style="position: absolute; ' + label.replace('%', '%%') + ' z-index: 5; padding: 6px 12px; border-radius: 10px; background: rgba(13,12,21,0.78); border: 1px solid rgba(255,255,255,0.12); %s font-size: 13px; color: rgba(255,255,255,0.78);">upcore://screens / <span data-slide-key>%s</span> '
            '<span style="color: #63D5FF;"><span data-slide-num>01</span> / %02d</span></div></div>') % (meta, imgs, MONO, e(SCREENS[0][0]), len(SCREENS))

def home_slides():
    hdr = bp.header_v2(None)
    cells = ''.join('<div style="min-width: 0;"><div style="font-size: clamp(26px, 2.6vw, 38px); font-weight: 800; letter-spacing: -0.02em; line-height: 1.1; white-space: nowrap; color: %s;">%s</div>'
                    '<div style="font-size: 14px; line-height: 1.4; color: rgba(255,255,255,0.78); margin-top: 4px;">%s</div></div>'
                    % ('#63D5FF' if i == 0 else ('#7FDB7A' if big.startswith('+') else '#FFFFFF'), e(big), e(small)) for i, (big, small) in enumerate(STATS))
    hero = ('<section id="top" class="hv-hero-full">%s'
            '<div style="position: relative; z-index: 6; width: 100%%; %s padding-top: clamp(88px, 12vh, 160px); padding-bottom: 40px; display: flex; flex-direction: column; gap: 28px;">'
            '<h1 style="margin: 0; font-size: clamp(38px, 4.6vw, 68px); line-height: 1.03; letter-spacing: -0.04em; font-weight: 800; max-width: 880px; text-shadow: 0 2px 24px rgba(13,12,21,0.6);">%s</h1>'
            '<p style="margin: 0; font-size: clamp(17px, 1.4vw, 21px); line-height: 1.55; color: rgba(255,255,255,0.86); max-width: 620px;">%s</p>'
            '<div class="uc-btns uc-btns--hero2" style="align-self: flex-start;">%s%s</div>'
            '<div style="margin-top: clamp(24px, 5vh, 64px); padding-top: 24px; border-top: 1px solid rgba(255,255,255,0.16); display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 20px 32px;">%s</div>'
            '</div></section>') % (bg_slider(), W, e(H1), e(SUB), btn_stand(True), bp.btn('Заказать бесплатный пилот', MAIL, False), cells)
    body = [CSS, hdr, hero, '<div style="padding-top: 112px;"></div>', bp.platform_v2(), bp.core_v2(), results(), bp.saas_v2(),
            bp.cta_v2(PILOT_H, PILOT_P), bp.footer()]
    return bp.page('UpCore — главная (слайды на весь экран)', '\n'.join(body), 5200, name='Home-slides')

# ======================================================================= 3. как Datadog
def home_datadog():
    hdr = bp.header_v2(None)
    hero = ('<section id="top" style="position: relative; overflow: hidden;">'
            '<div aria-hidden="true" style="position: absolute; left: 50%%; top: 40%%; width: 1400px; height: 900px; transform: translateX(-50%%); background: radial-gradient(closest-side, rgba(99,213,255,0.16), rgba(99,213,255,0)); pointer-events: none;"></div>'
            '<div style="position: relative; %s padding-top: clamp(36px, 4.4vw, 64px); text-align: center; display: flex; flex-direction: column; align-items: center; gap: 20px;">'
            '<h1 style="margin: 0; font-size: clamp(34px, 3.9vw, 58px); line-height: 1.05; letter-spacing: -0.04em; font-weight: 800; max-width: 1000px;">%s</h1>'
            '<p style="margin: 0; font-size: clamp(17px, 1.4vw, 21px); line-height: 1.55; color: rgba(255,255,255,0.82); max-width: 640px;">%s</p>'
            '<div class="uc-btns uc-btns--hero2" style="justify-content: center;">%s%s</div></div>'
            '<div class="hv-tilt" style="position: relative; max-width: 1180px; margin: clamp(32px, 4vw, 56px) auto 0; padding: 0 32px;"><div>%s</div></div>'
            '</section>') % (W, e(H1), e(SUB), btn_demo(), btn_stand(), bp.slider_web())
    strip = ('<section aria-label="UpCore в цифрах" style="%s padding-top: clamp(48px, 6vw, 88px); padding-bottom: clamp(56px, 6vw, 96px);">'
             '<div style="text-align: center; font-size: 15px; color: rgba(255,255,255,0.6); margin-bottom: 28px;">Точность и эффект на реальных командах</div>'
             '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 24px; text-align: center;">%s</div></section>') % (W, ''.join(
        '<div><div style="font-size: clamp(30px, 3vw, 44px); font-weight: 800; letter-spacing: -0.02em; line-height: 1.1; color: %s;">%s</div>'
        '<div style="font-size: 15px; color: rgba(255,255,255,0.72); margin-top: 6px;">%s</div></div>' % ('#63D5FF' if i == 0 else ('#7FDB7A' if b.startswith('+') else '#FFFFFF'), e(b), e(s))
        for i, (b, s) in enumerate(STATS)))

    def band(img, h2, text, link, rev=False, tint='#63D5FF', extra=''):
        imgcell = ('<div class="hv-band__img" style="background: radial-gradient(80%% 80%% at 30%% 30%%, %s33, rgba(13,12,21,0) 70%%), #12111C;">'
                   '<div class="hv-shot" style="width: 100%%; max-width: 640px; transform: rotate(-2deg);">%s</div></div>') % (tint, img)
        txt = ('<div class="hv-band__txt"><h2 style="margin: 0; font-size: clamp(28px, 2.8vw, 42px); line-height: 1.08; letter-spacing: -0.03em; font-weight: 800; max-width: 560px;">%s</h2>'
               '<p style="margin: 0; font-size: 18px; line-height: 1.6; color: %s; max-width: 540px;">%s</p>%s<div>%s</div></div>') % (h2, DIM, e(text), extra, link)
        return '<section class="hv-band%s hv-sec">%s</section>' % (' hv-band--rev' if rev else '', txt + imgcell if rev else imgcell + txt)

    link_stand = ('<a href="%s" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; min-height: 44px; font-weight: 700; color: #63D5FF; text-decoration: none;">Посмотреть демо-стенд ›</a>' % REG)
    core_extra = ('<div style="display: flex; flex-wrap: wrap; gap: 12px 40px; max-width: 540px;">'
                  '<div><div style="font-size: 15px; color: rgba(255,255,255,0.6);">Списано за месяц</div><div style="font-size: 34px; font-weight: 800;">160 ч</div></div>'
                  '<div><div style="font-size: 15px; color: rgba(255,255,255,0.6);">Реально решённых задач</div><div style="font-size: 34px; font-weight: 800; color: #63D5FF;">80 ч</div></div>'
                  '<div><div style="font-size: 15px; color: rgba(255,255,255,0.6);">Скрытые потери</div><div style="font-size: 34px; font-weight: 800; color: #F08A8A;">−140 тыс. ₽ / мес</div></div></div>')
    b1 = band(shot('04-code', 'Код — результирующий код, контрибуция, архитектура и уровень багов'),
              'Считаем <span style="color: #63D5FF;">инженерную ценность кода</span>, а не строки и часы за экраном',
              'Детерминированная модель (калибровка на 300 000+ MR) оценивает трудоёмкость изменений так же, как Senior-ревьюер, — за 1 секунду и без слежки за сотрудниками.',
              link_stand, extra=core_extra)
    b2 = band(shot('13-losses', 'Потери — потери в рублях и реальная ставка'),
              'Окупаемость платформы на команде из 100 инженеров: <span style="color: #7FDB7A;">≈6,5 млн ₽</span> в месяц',
              'До +30% фактической выработки за счёт прозрачности, −20% time-to-market, 2,5 ставки тимлидов освобождается от рутинного ревью. ≈78 млн ₽ в год на команду, ≈780 тыс. ₽ на разработчика.',
              '<a href="#contacts" style="display: inline-flex; align-items: center; min-height: 44px; font-weight: 700; color: #63D5FF; text-decoration: none;">Заказать бесплатный пилот ›</a>', rev=True, tint='#53C04D')
    acc_items = []
    for i, (key, mod, num, roles, t, fact, lis, q, more_t) in enumerate(PLATFORM_V2):
        line, txt = ACC[key]
        items = ''.join('<li style="font-size: 16px; line-height: 1.5; color: %s;"><b style="color: #FFFFFF; font-weight: 600;">%s</b> %s</li>' % (DIM, e(a), e(b)) for a, b in lis)
        acc_items.append(
            '<details name="hv-prod"%s><summary><span><span style="color: %s;">UpCore</span><span class="uc-pname uc-pm uc-pm-%s" style="color: %s;">.%s</span>'
            ' <span style="font-weight: 400; color: rgba(255,255,255,0.6); font-size: 17px;">— %s</span></span></summary>'
            '<div style="padding: 0 0 24px; display: flex; flex-direction: column; gap: 14px;">'
            '<div class="hv-acc__img"><div class="hv-shot" style="border-color: %s55;">%s</div></div>'
            '<div style="border-left: 3px solid %s; padding: 4px 0 4px 14px; font-size: 16px; line-height: 1.5; color: rgba(255,255,255,0.88);"><b style="color: %s;">Факт:</b> %s</div>'
            '<ul style="margin: 0; padding: 0 0 0 18px; display: flex; flex-direction: column; gap: 8px;">%s</ul>'
            '<div style="font-size: 15px; color: rgba(255,255,255,0.6);">%s · %s</div><div>%s</div></div></details>' % (
                ' open' if i == 0 else '', '#FFFFFF', key, txt, mod, e(t), line, shot(SHOT[key], SHOT_CAP[key]), line, txt, e(fact), items, e(q), e(roles), more(key)))
    accordion = ('<section id="products" class="hv-sec" style="background: #0B0A12;"><div style="%s padding-top: clamp(72px, 8vw, 112px); padding-bottom: clamp(96px, 12vw, 200px);">'
                 '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 16px 48px; margin-bottom: 40px;">'
                 '<h2 style="margin: 0; font-size: clamp(32px, 3.4vw, 52px); letter-spacing: -0.03em; line-height: 1.05; font-weight: 800;">Одна платформа — четыре задачи C-Level</h2>'
                 '<p style="margin: 0; max-width: 440px; color: %s; font-size: 17px; line-height: 1.55;">Один read-only коннект к Git закрывает контроль грейдов, ROI от ИИ, бюджетов и код-ревью.</p></div>'
                 '<div class="hv-acc"><div style="min-width: 0;">%s</div></div></div></section>') % (W, DIM, ''.join(acc_items))
    theses = ('<section style="%s padding-top: clamp(72px, 8vw, 112px); padding-bottom: 32px;"><div class="hv-cols4">%s</div></section>') % (W, ''.join(
        '<div><div style="font-size: 19px; font-weight: 700; line-height: 1.25; margin-bottom: 10px;%s">%s</div><div style="font-size: 16px; line-height: 1.55; color: %s;">%s</div></div>'
        % (' color: #63D5FF;' if a in ('Фильтрация 100% шума', 'Математика вместо ИИ') else '', e(a), DIM, e(b)) for a, b in bp.CORE_V2_CARDS))
    body = [CSS, hdr, hero, strip, b1, b2, accordion, theses, '<div style="padding-top: 72px;">%s</div>' % bp.saas_v2(), final_center(), bp.footer()]
    return bp.page('UpCore — главная (Datadog)', '\n'.join(body), 6000, name='Home-datadog')

# ======================================================================= раунд 115: по 3 подварианта первого экрана для «слайдов» и «Datadog»
# Ниже первого экрана — то же, что у базового варианта (меняется только секция #top).
import re as _re

def _swap_hero(html, hero):
    i = html.index('<section id="top"')
    j = html.index('</section>', i) + len('</section>')
    return html[:i] + hero + html[j:]

def _stats(size='clamp(26px, 2.6vw, 38px)', cap=14, center=False, cols='repeat(auto-fit, minmax(190px, 1fr))', gap='20px 32px'):
    cells = ''.join('<div style="min-width: 0;"><div style="font-size: %s; font-weight: 800; letter-spacing: -0.02em; line-height: 1.1; white-space: nowrap; color: %s;">%s</div>'
                    '<div style="font-size: %dpx; line-height: 1.4; color: rgba(255,255,255,0.78); margin-top: 4px;">%s</div></div>'
                    % (size, '#63D5FF' if i == 0 else ('#7FDB7A' if big.startswith('+') else '#FFFFFF'), e(big), cap, e(small)) for i, (big, small) in enumerate(STATS))
    return '<div style="display: grid; grid-template-columns: %s; gap: %s;%s">%s</div>' % (cols, gap, ' text-align: center;' if center else '', cells)

def _btns(center=False):
    return ('<div class="uc-btns uc-btns--hero2" style="%s">%s%s</div>'
            % ('justify-self: center; align-self: center;' if center else 'align-self: flex-start;', btn_stand(True), bp.btn('Заказать бесплатный пилот', MAIL, False)))

H1_SPLIT = ('Цифровой тимлид', '[[автоматически оценивает эффективность]] вашей разработки')

# ---- 2A. Всё по центру: крупный заголовок посередине экрана, равномерное затемнение, цифры внизу по центру
def home_slides_a():
    ov = ['radial-gradient(70% 70% at 50% 45%, rgba(13,12,21,0.88), rgba(13,12,21,0.66) 70%, rgba(13,12,21,0.6) 100%)',
          'linear-gradient(180deg, rgba(13,12,21,0.5) 0%, rgba(13,12,21,0) 20%, rgba(13,12,21,0) 65%, rgba(13,12,21,0.96) 100%)']
    hero = ('<section id="top" class="hv-hero-full" style="align-items: center;">%s'
            '<div style="position: relative; z-index: 6; width: 100%%; %s padding-top: clamp(56px, 9vh, 120px); padding-bottom: 40px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 26px;">'
            '<h1 style="margin: 0; font-size: clamp(40px, 5.4vw, 80px); line-height: 1.02; letter-spacing: -0.045em; font-weight: 800; max-width: 1120px; text-shadow: 0 2px 30px rgba(13,12,21,0.7);">%s</h1>'
            '<p style="margin: 0; font-size: clamp(17px, 1.4vw, 21px); line-height: 1.55; color: rgba(255,255,255,0.88); max-width: 640px;">%s</p>'
            '%s<div style="width: 100%%; margin-top: clamp(24px, 6vh, 72px); padding-top: 24px; border-top: 1px solid rgba(255,255,255,0.16);">%s</div>'
            '</div></section>') % (bg_slider(ov, 'left: 50%; transform: translateX(-50%); top: 20px;'), W, e(H1), e(SUB), _btns(True), _stats(center=True))
    return _swap_hero(home_slides(), hero)

# ---- 2B. Кино: огромный заголовок внизу слева, справа от него — абзац и кнопки; цифры — тонкой строкой в самом низу
def home_slides_b():
    ov = ['linear-gradient(180deg, rgba(13,12,21,0.6) 0%, rgba(13,12,21,0.15) 25%, rgba(13,12,21,0.55) 55%, rgba(13,12,21,0.97) 100%)',
          'linear-gradient(90deg, rgba(13,12,21,0.55) 0%, rgba(13,12,21,0) 70%)']
    hero = ('<section id="top" class="hv-hero-full">%s'
            '<div style="position: relative; z-index: 6; width: 100%%; %s padding-top: 160px; padding-bottom: 32px;">'
            '<div style="display: flex; flex-wrap: wrap; gap: 28px 56px; align-items: flex-end; justify-content: space-between;">'
            '<h1 style="flex: 1 1 760px; min-width: 0; margin: 0; font-size: clamp(42px, 5vw, 76px); line-height: 0.98; letter-spacing: -0.05em; font-weight: 800; text-shadow: 0 2px 30px rgba(13,12,21,0.7);">%s<br>%s</h1>'
            '<div class="hv-col-btns" style="flex: 0 1 340px; min-width: 0; display: flex; flex-direction: column; gap: 22px; padding-bottom: 8px;">'
            '<p style="margin: 0; font-size: 19px; line-height: 1.55; color: rgba(255,255,255,0.88);">%s</p>%s</div></div>'
            '<div style="margin-top: clamp(28px, 5vh, 56px); padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.16);">%s</div>'
            '</div></section>') % (bg_slider(ov), W, e(H1_SPLIT[0]), e(H1_SPLIT[1]), e(SUB), _btns(),
                                   _stats('clamp(22px, 2vw, 30px)', 13, cols='repeat(auto-fit, minmax(180px, 1fr))'))
    return _swap_hero(home_slides(), hero)

# ---- 2C. Панель: слева тёмная стеклянная панель с текстом и цифрами 2×2, справа экраны почти без затемнения
def home_slides_c():
    ov = ['linear-gradient(90deg, rgba(13,12,21,0.7) 0%, rgba(13,12,21,0.35) 45%, rgba(13,12,21,0.12) 100%)',
          'linear-gradient(180deg, rgba(13,12,21,0.35) 0%, rgba(13,12,21,0) 15%, rgba(13,12,21,0) 80%, rgba(13,12,21,0.7) 100%)']
    hero = ('<section id="top" class="hv-hero-full" style="align-items: center;">%s'
            '<div style="position: relative; z-index: 6; width: 100%%; %s padding-top: 48px; padding-bottom: 48px;">'
            '<div style="max-width: 600px; padding: clamp(28px, 3vw, 44px); border-radius: 28px; background: rgba(13,12,21,0.82); border: 1px solid rgba(99,213,255,0.25); '
            'backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); box-shadow: 0 40px 120px rgba(0,0,0,0.5); display: flex; flex-direction: column; gap: 22px;">'
            '<h1 style="margin: 0; font-size: clamp(34px, 3.4vw, 52px); line-height: 1.05; letter-spacing: -0.04em; font-weight: 800;">%s</h1>'
            '<p style="margin: 0; font-size: 18px; line-height: 1.55; color: rgba(255,255,255,0.84);">%s</p>%s'
            '<div style="padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.12);">%s</div></div>'
            '</div></section>') % (bg_slider(ov), W, e(H1), e(SUB), _btns(),
                                   _stats('clamp(24px, 2.2vw, 32px)', 13, cols='repeat(2, minmax(0, 1fr))', gap='18px 24px'))
    return _swap_hero(home_slides(), hero)

def _dd_hero(text_html, shot_html, extra_style=''):
    return ('<section id="top" style="position: relative; overflow: hidden;%s">'
            '<div aria-hidden="true" style="position: absolute; left: 50%%; top: 40%%; width: 1400px; height: 900px; transform: translateX(-50%%); background: radial-gradient(closest-side, rgba(99,213,255,0.16), rgba(99,213,255,0)); pointer-events: none;"></div>'
            '%s%s</section>') % (extra_style, text_html, shot_html)

# ---- 3A. Компактный текст в две строки, экран крупнее и ближе
def home_datadog_a():
    txt = ('<div style="position: relative; %s padding-top: clamp(28px, 3.4vw, 48px); text-align: center; display: flex; flex-direction: column; align-items: center; gap: 16px;">'
           '<h1 style="margin: 0; font-size: clamp(30px, 3.2vw, 48px); line-height: 1.08; letter-spacing: -0.035em; font-weight: 800; max-width: 1200px;">%s<br>%s</h1>'
           '<p style="margin: 0; font-size: 18px; line-height: 1.5; color: rgba(255,255,255,0.8);">%s</p>'
           '<div class="uc-btns uc-btns--hero2" style="justify-content: center;">%s%s</div></div>') % (W, e(H1_SPLIT[0]), e(H1_SPLIT[1]), e(SUB), btn_demo(), btn_stand())
    shot_html = ('<div class="hv-tilt" style="position: relative; max-width: 1320px; margin: 28px auto 0; padding: 0 24px;">'
                 '<div style="transform: rotateX(20deg) rotateZ(-3deg) scale(.98);">%s</div></div>') % bp.slider_web()
    return _swap_hero(home_datadog(), _dd_hero(txt, shot_html))

# ---- 3B. Текст слева, экран справа в наклоне «уходит» за край
def home_datadog_b():
    txt = ('<div style="position: relative; z-index: 2; flex: 0 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 24px;">'
           '<h1 style="margin: 0; font-size: clamp(36px, 3.8vw, 56px); line-height: 1.04; letter-spacing: -0.04em; font-weight: 800;">%s</h1>'
           '<p style="margin: 0; font-size: 19px; line-height: 1.55; color: rgba(255,255,255,0.82);">%s</p>'
           '<div class="uc-btns uc-btns--hero2 hv-flex-btns">%s%s</div>%s</div>') % (e(H1), e(SUB), btn_demo(), btn_stand(),
                                                                        _stats('26px', 13, cols='repeat(2, minmax(0, 1fr))', gap='16px 24px').replace('display: grid;', 'display: grid; margin-top: 8px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.12);', 1))
    shot_html = ('<div class="hv-tilt" style="flex: 1 1 560px; min-width: 0; margin-right: -220px;">'
                 '<div style="transform: rotateY(-22deg) rotateX(8deg) rotateZ(1deg); transform-origin: 0 50%%; width: 980px; max-width: none;">%s</div></div>') % bp.slider_web()
    inner = '<div style="position: relative; %s padding-top: clamp(40px, 5vw, 72px); padding-bottom: 80px; display: flex; gap: 40px; align-items: center;">%s%s</div>' % (W, txt, shot_html)
    return _swap_hero(home_datadog(), _dd_hero(inner, ''))

# ---- 3C. Крупный заголовок по центру, цифры строкой под кнопками, экран лежит «столом» и уходит в темноту
def home_datadog_c():
    txt = ('<div style="position: relative; %s padding-top: clamp(32px, 4vw, 56px); text-align: center; display: flex; flex-direction: column; align-items: center; gap: 18px;">'
           '<h1 style="margin: 0; font-size: clamp(40px, 5vw, 76px); line-height: 1.0; letter-spacing: -0.045em; font-weight: 800; max-width: 1180px;">%s</h1>'
           '<p style="margin: 0; font-size: 18px; line-height: 1.5; color: rgba(255,255,255,0.8); max-width: 640px;">%s</p>'
           '<div class="uc-btns uc-btns--hero2" style="justify-content: center;">%s%s</div>'
           '<div style="width: 100%%; max-width: 1000px; margin-top: 12px;">%s</div></div>') % (W, e(H1), e(SUB), btn_demo(), btn_stand(),
                                                                                          _stats('24px', 13, center=True, cols='repeat(4, minmax(0, 1fr))', gap='12px 24px'))
    shot_html = ('<div class="hv-tilt" style="position: relative; max-width: 1400px; margin: 24px auto 0; padding: 0 24px; '
                 '-webkit-mask-image: linear-gradient(180deg, #000 30%%, transparent 95%%); mask-image: linear-gradient(180deg, #000 30%%, transparent 95%%);">'
                 '<div style="transform: rotateX(42deg) scale(.96); transform-origin: 50%% 0;">%s</div></div>') % bp.slider_web()
    return _swap_hero(home_datadog(), _dd_hero(txt, shot_html))
