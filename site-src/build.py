"""Static site generator for the 白川総合企画 corporate site.

    python site-src/build.py          -> writes ../site/

Pages follow the site plan's six templates (A home, B index, C service detail x5,
D corporate content, E form, F legal text). The home page is the 3D top page in website/c-3d/, rewired into the site (home3d).
Links are relative and end in index.html, so the output works from any folder or host.
"""
import json, re, shutil
from pathlib import Path
from content import (CO, SERVICES, BY, LIFE, DIVISION_MESSAGE, GREETING, HISTORY, BUSINESS, VISION,
                     WHY, JOBS, BENEFITS, CONTACT_TYPES, PRIVACY, tbc)

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
OUT = ROOT / 'site'
LOGO_DIR = ROOT / 'logo-19'
SEARCH = ('A Japanese corporate website for a Tokyo company that builds and looks after homes, from land survey and construction to landscaping, building materials and insurance. '
          'Visitors browse five service pages, company and recruiting pages, and an enquiry form. Calm drawing-set styling: indigo on white with ruled blueprint bands, title blocks and labelled grey photo slots.')
FONTS = 'https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@500;700;900&family=Noto+Sans+JP:wght@400;500;700&display=swap'

LOGO = ('<svg viewBox="0 0 256 256" aria-hidden="true" focusable="false"><rect x="40" y="40" width="48" height="176" fill="#165e83" opacity=".5"/>'
        '<rect x="104" y="40" width="48" height="176" fill="#165e83"/><rect x="168" y="40" width="48" height="176" fill="#223a70"/>'
        '<path d="M36 124C96 104 160 144 220 124V148C160 168 96 128 36 148Z" fill="#fffffc"/></svg>')
NORTH = ('<svg viewBox="0 0 40 40" aria-hidden="true" focusable="false"><circle cx="20" cy="20" r="17" fill="none" stroke="#223a70" stroke-width="1.5"/>'
         '<path d="M20 5L26 27L20 23L14 27Z" fill="#223a70"/><text x="20" y="38.5" font-size="7" text-anchor="middle" fill="#223a70" font-family="sans-serif">N</text></svg>')
PERSON = ('<svg viewBox="0 0 72 72" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="square">'
          '<circle cx="36" cy="26" r="12"/><path d="M12 66c0-14 10.7-22 24-22s24 8 24 22"/><path d="M28 44l8 10 8-10"/></svg>')

NAV = [
    ('企業情報', 'company/', [('事業部', 'company/division/'), ('トップメッセージ', 'company/message/'), ('会社概要', 'company/overview/')]),
    ('サービス', 'service/', [('サービス一覧', 'service/')] + [(s['name'], f"service/{s['slug']}/") for s in SERVICES]),
    ('採用情報', 'recruit/', []),
    ('お問合せ', 'contact/', []),
]


class Page:
    def __init__(self, path):
        self.path = path                       # '' or 'service/construction/'
        self.depth = path.count('/')
        self.R = '../' * self.depth

    def u(self, p):
        """Relative URL to another page path ('' = home)."""
        return self.R + p + 'index.html'

    def a(self, p):
        """Relative URL to an asset at the site root."""
        return self.R + p


# Illustrations (site-src/images/, see images.md): id -> alt text. Files are web/<id>-<width>.webp.
IMG_DIR = SRC / 'images' / 'web'
ALT = {
    'L-survey': '区画の地層断面と、三脚に据えた測量機器・境界杭・ボーリングコアのイラスト',
    'L-construction': '骨組みの半分と仕上がった半分が並ぶ、建築中の木造二階建て住宅のイラスト',
    'L-landscape': '飛び石のアプローチと植栽、シンボルツリーのある住宅外構のイラスト',
    'L-products': '木材・瓦・キッチン・給湯器・照明・椅子などの建築資材と住宅設備のイラスト',
    'L-insurance': '点線の円に包まれた住宅と、書類ファイル・工具箱のイラスト',
    'L-all': '測量、建築、造園、資材販売、保険の5事業を並べたイラスト',
    'R-lead-survey': '境界杭と水糸が張られ、中央に測量機器を据えた造成済みの住宅用地',
    'R-lead-construction': '道路側から見た、木の外壁と切妻屋根の新築二階建て住宅',
    'R-lead-landscape': '飛び石のアプローチと砂利、シンボルツリーのモミジがある住宅の前庭',
    'R-lead-products': '木材の束、床材やタイルの見本、キッチンが並ぶ明るい建材ショールーム',
    'R-lead-insurance': '雨上がりの静かな住宅街に建つ、窓に明かりの灯る二階建ての家',
    'R-lead-all': '測量、建築、造園、資材販売、保険の5事業の写真を並べたもの',
    'P-survey': '土質サンプルから測量図、基礎伏図へとつながる流れのイラスト',
    'P-construction': '骨組みの状態から、明かりの灯る完成した住まいへと変わる住宅のイラスト',
    'P-landscape': '住まいと庭と街並みが一体となり、木が年月とともに育つ様子のイラスト',
    'P-products': '素材サンプルを並べ、いくつかを選び出したテーブルのイラスト',
    'P-insurance': '住宅から建物の記録、保険の書類へと一本の線でつながるイラスト',
    'F-survey': '現地測量、ボーリング調査、報告書、基礎図面へと進む流れのイラスト',
    'F-construction': 'ご相談から現地調査、設計、契約、施工、検査、アフターまでの流れのイラスト',
    'F-landscape': '整地から施工、完成、成長した庭へと変わる外構の流れのイラスト',
    'F-products': 'カタログ選定から在庫、配送、設置までの流れのイラスト',
    'F-insurance': 'ご相談から契約、被害の発生、修繕までの流れのイラスト',
    'C-house': '外構まで完成した新築の木造二階建て住宅のイラスト',
    'C-shop': '改装後の飲食店の店内のイラスト',
    'C-roof': '足場を組み、屋根と外壁を改修中の戸建住宅のイラスト',
    'C-garden-old': '松と庭石を残し、砂利と飛び石で手入れしやすくした和風庭園のイラスト',
    'C-office-green': '植栽と緑地のある小さな事業所ビルのイラスト',
    'C-slope': '傾斜地に測量機器を据え、造成計画を点線で示したイラスト',
    'C-desk': '古地図、調査報告書、虫眼鏡を並べた机のイラスト',
    'C-wall': '古い石積み擁壁と背後の地層断面のイラスト',
    'C-interior': '家具と照明をコーディネートした新築住宅の室内のイラスト',
    'C-supply': '木材と建築資材を積んだトラックのイラスト',
    'C-kitchen': '入れ替えたキッチン、給湯器、トイレと、以前の設備を点線で示したイラスト',
    'C-review': '保険の書類を並べて整理しているテーブルのイラスト',
    # Photos (R-*): stand-ins until the real shoot, always shown with the 写真はイメージ label
    'R-office': '図面や素材サンプルを広げた木のテーブルがある、明るいオフィスの写真',
    'R-team': '木のテーブルで住宅の図面を指し示しながら打合せをするスタッフの手元の写真',
    'R-recruit': '建築中の木造住宅の現場を歩く、紺の作業着と白いヘルメットの二人の後ろ姿の写真',
    'R-mem-construction': '木造住宅の骨組みで梁の作業をする大工の後ろ姿の写真',
    'R-mem-landscape': '軍手をした手で庭に低木を植えている手元の写真',
    'R-mem-survey': '更地で測量機器をのぞく測量士の後ろ姿の写真',
    'R-mem-products': '資材倉庫で木材やタイルの見本をチェックリストと照らし合わせる手元の写真',
    'R-mem-insurance': '間取り図と書類を前に、お客様へ説明する担当者の後ろ姿の写真',
    'R-benefit': '先輩の手が若手の手を支えながら、かんなで木材を削る研修の手元の写真',
}
PHOTO_TAG = '写真はイメージ'
CASE_IMG = {'construction': ['C-house', 'C-shop', 'C-roof'], 'landscape': ['C-house', 'C-garden-old', 'C-office-green'],
            'survey': ['C-slope', 'C-desk', 'C-wall'], 'products': ['C-interior', 'C-supply', 'C-kitchen'],
            'insurance': ['C-house', 'C-roof', 'C-review']}


def img_info(img):
    """(large width, small width, height/width) read from the files in images/web."""
    ws = sorted(int(f.stem.rsplit('-', 1)[1]) for f in IMG_DIR.glob(f'{img}-*.webp'))
    assert len(ws) == 2, f'missing web image for {img}: run site-src/images/make.py'
    from PIL import Image
    with Image.open(IMG_DIR / f'{img}-{ws[1]}.webp') as im:
        return ws[1], ws[0], im.height / im.width


def lead(slug):
    """The lead image of a service: its stand-in photo once made (marketability review, 22 Dec), else the drawing."""
    return f'R-lead-{slug}' if (IMG_DIR / f'R-lead-{slug}-800.webp').exists() else f'L-{slug}'


def ph(label, cls='', tag=None, img=None, sizes='(min-width: 1040px) 560px, 100vw'):
    """An image slot. With img (an illustration id) it shows that picture; without, a placeholder naming the photo still to come."""
    if img and img.startswith('R-'):          # a stand-in photo: fills the frame, always labelled
        tag, cls = tag or PHOTO_TAG, f'{cls} photo'
    t = f'<span class="tag">{tag}</span>' if tag else ''
    if img:
        big, small, r = img_info(img)
        src = lambda w: f'@@R@@img/{img}-{w}.webp'
        return (f'<div class="ph pic {cls}">{t}<img src="{src(big)}" srcset="{src(small)} {small}w, {src(big)} {big}w" sizes="{sizes}" '
                f'width="{big}" height="{round(big * r)}" alt="{ALT[img]}" loading="lazy" decoding="async"></div>')
    return f'<div class="ph {cls}" role="img" aria-label="写真枠:{label}">{t}<span>写真:{label}</span></div>'


def tb(cells):
    """Drawing title block (表題欄): north arrow + label/value cells."""
    return '<div class="tb" aria-hidden="true"><div class="na">' + NORTH + '</div>' + ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in cells) + '</div>'


def frame(label, cells, cls='wide', img=None):
    # a page's lead picture: eager, full width
    p = ph(label, cls, img=img, sizes='(min-width: 1200px) 1140px, 100vw')
    p = p.replace(' loading="lazy"', ' fetchpriority="high"')
    return f'<div class="frame">{p}{tb(cells)}</div>'


def sentences(text, limit):
    """Whole sentences from text, as many as fit in limit characters (at least one)."""
    out = ''
    for part in re.findall(r'[^。]+。?', text):
        if out and len(out) + len(part) > limit:
            break
        out += part
    return out


JP = r'[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]'


def jp_punct(html, js=False):
    """Full-width （）：？！ next to Japanese text, as Japanese corporate copy is set. Styles are left alone."""
    def fix(t):
        t = re.sub(rf'(?<={JP})\(|\((?={JP})', '（', t)
        t = re.sub(r'（([^()（）<>]{0,40}?)\)', r'（\1）', t)
        t = re.sub(rf'(?<={JP}):(?!//)', '：', t)
        t = re.sub(rf'(?<={JP})\?', '？', t)
        return re.sub(rf'(?<={JP})!', '！', t)
    def code(t):  # in scripts, only quoted strings change, never regexes or code
        return re.sub(r"'[^'\n]*'|`[^`]*`", lambda m: fix(m.group()), t)
    if js:
        return code(html)
    parts = re.split(r'(<style\b.*?</style>|<script\b.*?</script>)', html, flags=re.S)
    return ''.join(p if p.startswith('<style') else code(p) if p.startswith('<script') else fix(p) for p in parts)


def tel_html():
    if CO.get('tel_tbc'):
        return CO['tel']
    return f'<a href="tel:{CO["tel"].replace("-", "")}">{CO["tel"]}</a>'


def crumbs(pg, items):
    lis = [f'<li><a href="{pg.u("")}">ホーム</a></li>']
    for i, (name, path) in enumerate(items):
        last = i == len(items) - 1
        lis.append(f'<li><span aria-current="page">{name}</span></li>' if last else f'<li><a href="{pg.u(path)}">{name}</a></li>')
    return '<nav class="crumb" aria-label="パンくずリスト"><ol>' + ''.join(lis) + '</ol></nav>'


def crumb_ld(pg, items, base='https://example.jp/'):
    # Domain not decided yet: relative paths are kept as "item" ids until it is.
    lst = [{'@type': 'ListItem', 'position': 1, 'name': 'ホーム', 'item': '/'}]
    for i, (name, path) in enumerate(items):
        lst.append({'@type': 'ListItem', 'position': i + 2, 'name': name, 'item': '/' + path})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': lst}


def page_head(pg, crumb_items, en, h1, lede='', *, catch='', vt='', photo=None, cls=''):
    right = f'<p class="lede">{lede}</p>' if lede else ''
    v = f'<span class="vt">{vt}</span><br>' if vt else ''
    c = f'<p class="catch">{catch}</p>' if catch else ''
    fr = frame(photo[0], photo[1], img=photo[2] if len(photo) > 2 else None) if photo else ''
    solo = '' if right else ' solo'
    return (f'<section class="ph-band {cls}"><div class="w">{crumbs(pg, crumb_items)}'
            f'<div class="page-h{solo}"><div>{v}<span class="en">{en}</span><h1>{h1}</h1>{c}</div>{right}</div>{fr}</div></section>')


def sec(inner, n=False, id_=None, cls='', label=None):
    i = f' id="{id_}"' if id_ else ''
    lab = f' aria-labelledby="{label}"' if label else ''
    return f'<section class="sec{" n" if n else ""} {cls}"{i}{lab}><div class="w">{inner}</div></section>'


def head2(en, h2, id_=None, lede=''):
    i = f' id="{id_}"' if id_ else ''
    l = f'<p class="lede">{lede}</p>' if lede else ''
    return f'<div class="sec-head"><span class="en">{en}</span><h2 class="h2"{i}>{h2}</h2>{l}</div>'


def cred():
    return (f'<dl class="cred"><div><dt>建設業許可</dt><dd>{CO["licence"]}</dd></div>'
            f'<div><dt>建築士事務所登録</dt><dd>{CO["arch"]}</dd></div>'
            f'<div><dt>保険代理店</dt><dd>{CO["ins"]}</dd></div>'
            f'<div><dt>代表者</dt><dd>{CO["rep"]}</dd></div></dl>')


def cta(pg, type_=None, h2='まずは、ひとつの窓口にご相談ください。', p='土地のこと、建物のこと、庭や設備、保険のこと。どの相談も同じ窓口がお受けします。', en='Contact'):
    q = f'?type={type_}' if type_ else ''
    return (f'<section class="cta" aria-labelledby="cta-h"><div class="w"><div><span class="en">{en}</span><h2 id="cta-h">{h2}</h2><p>{p}</p></div>'
            f'<div><div class="num">{tel_html()}<small>{CO["hours"]} · 電話番号は仮のものです</small></div>'
            f'<a class="btn w2" href="{pg.u("contact/")}{q}">フォームで相談する</a></div></div></section>')


def life_links(pg, current=None, label='住まいの一生'):
    """The five stages as links (service pages and service index)."""
    out = []
    for s in LIFE:
        cur = ' aria-current="page"' if current == s['slug'] else ''
        out.append(f'<li><a class="stop verb-{s["verb"]}" href="{pg.u("service/" + s["slug"] + "/")}"{cur}><i aria-hidden="true">{s["k"]}</i>'
                   f'<b>{s["stage"]}</b><small>{s["name"]}</small><span class="ln">{s["line"]}</span></a></li>')
    return f'<nav class="life" aria-label="{label}"><ul class="stops">{"".join(out)}</ul></nav>'


def header(pg, current):
    items, drawer = [], []
    for name, path, kids in NAV:
        cur = ' aria-current="page"' if current == path else ''
        sub = ''
        if kids:
            sub = '<ul class="sub">' + ''.join(
                f'<li><a href="{pg.u(p)}"{" aria-current=\"page\"" if pg.path == p else ""}>{n}</a></li>' for n, p in kids) + '</ul>'
        items.append(f'<li><a href="{pg.u(path)}"{cur}>{name}</a>{sub}</li>')
        dk = ''.join(f'<li><a href="{pg.u(p)}"{" aria-current=\"page\"" if pg.path == p else ""}>{n}</a></li>' for n, p in kids if p != path)
        drawer.append(f'<li><a href="{pg.u(path)}"{" aria-current=\"page\"" if pg.path == path else ""}>{name}</a>{"<ul class=sub>" + dk + "</ul>" if dk else ""}</li>')
    brand = f'<a class="brand" href="{pg.u("")}">{LOGO}<span><b>{CO["name"]}</b><small>{CO["roman"]}</small></span></a>'
    return (f'<a class="skip" href="#main">本文へ移動</a>'
            f'<header class="hd"><div class="w">{brand}'
            f'<nav class="nav" aria-label="グローバル"><ul>{"".join(items)}</ul></nav>'
            f'<div class="tel"><b>{tel_html()}</b><small>{CO["hours"]}</small></div>'
            f'<a class="btn" href="{pg.u("contact/")}">お問合せ</a>'
            f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span class="vh">メニュー</span></button></div>'
            f'<div class="drawer" id="drawer" hidden><div class="w"><ul>{"".join(drawer)}</ul>'
            f'<div class="call"><b>{tel_html()}</b><small>{CO["hours"]}</small><a class="btn" href="{pg.u("contact/")}">フォームで相談する</a></div></div></div></header>')


def footer(pg):
    brand = f'<a class="brand" href="{pg.u("")}">{LOGO}<span><b>{CO["name"]}</b><small>{CO["roman"]}</small></span></a>'
    col = lambda h, links: f'<div><h2>{h}</h2><ul>' + ''.join(f'<li><a href="{pg.u(p)}">{n}</a></li>' for n, p in links) + '</ul></div>'
    return (f'<footer class="ft"><div class="w"><div>{brand}<address>{CO["legal"]}<br>{CO["zip"]} {CO["addr"]}<br>'
            f'TEL {tel_html()}({CO["hours"]})</address></div>'
            + col('企業情報', [('企業情報', 'company/'), ('事業部', 'company/division/'), ('トップメッセージ', 'company/message/'), ('会社概要', 'company/overview/')])
            + col('サービス', [('サービス一覧', 'service/')] + [(s['name'], f"service/{s['slug']}/") for s in SERVICES])
            + col('ご案内', [('採用情報', 'recruit/'), ('お問合せ', 'contact/'), ('プライバシーポリシー', 'privacy/')])
            + f'<div class="cp"><span>建設業許可:{CO["licence"]} · 建築士事務所登録:{CO["arch"]} · 保険代理店登録:{CO["ins"]}</span>'
              f'<small>Copyright © Shirakawa Sogo Kikaku Co., Ltd. All Rights Reserved.</small></div></div></footer>')


def doc(pg, title, desc, body, current, jsonld=(), body_cls=''):
    body = body.replace('@@R@@', pg.R)
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in jsonld)
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="ja_JP">
<meta name="theme-color" content="#fffffc">
<link rel="icon" href="{pg.a('favicon.ico')}" sizes="48x48">
<link rel="icon" href="{pg.a('favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{pg.a('apple-touch-icon.png')}">
<link rel="manifest" href="{pg.a('site.webmanifest')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{pg.a('assets/site.css')}">
{ld}
</head>
<body class="{body_cls}">
{header(pg, current)}
<main id="main">
{body}
</main>
{footer(pg)}
<script src="{pg.a('assets/site.js')}" defer></script>
</body>
</html>
'''


def strip(s):
    return re.sub(r'<[^>]+>', '', s)


# =====================================================================================
# B  Service index
# =====================================================================================
def service_index():
    pg = Page('service/')
    rows = ''.join(f'''<li class="svc-row verb-{s['verb']}">{ph(s['div_ph'], img=lead(s['slug']), sizes='(min-width: 1040px) 360px, 100vw')}<div><span class="vt">{s['stage']} · {s['stage_en'].upper()}</span>
      <h2>{s['name']}</h2><span class="en">{s['en']}</span><p>{s['summary']}</p><a class="lk" href="{pg.u('service/' + s['slug'] + '/')}">{s['name']}を見る</a></div></li>''' for s in SERVICES)
    body = (page_head(pg, [('サービス一覧', 'service/')], 'Service', 'サービス一覧',
                      '当社が提供するサービスをご紹介します。「建てる、彩る、支える」を合言葉に、住まいと暮らしにかかわる5つの事業を展開しています。各事業は独立した専門性を持ちながら、互いに連携することで、土地探しの後の調査から建物の完成、その後の暮らしまでを一貫してサポートします。',
                      photo=('5事業のコラージュ', [('図番', 'S-00'), ('件名', 'サービス一覧'), ('窓口', 'ひとつ')], lead('all'))) +
            f'<div class="w" style="padding-top:8px">{life_links(pg, None, "住まいの一生:5つの事業")}</div>' +
            sec(f'{head2("Five Services", "土地を知ることから、引き渡しの後まで。", "svc-h")}<ul class="svc-list">{rows}</ul>', label='svc-h') +
            cta(pg))
    return pg, doc(pg, 'サービス一覧|白川総合企画', '建築・土木、造園・外構、測量・地質調査、建築資材・住宅関連商品販売、保険代理店。白川総合企画の5つの事業をご紹介します。', body, 'service/',
                   [crumb_ld(pg, [('サービス一覧', 'service/')])])


# =====================================================================================
# C  Service detail (x5)
# =====================================================================================
def service(s):
    pg = Page(f"service/{s['slug']}/")
    v = s['verb']
    a, aj, b, bj = s['policy']
    crumb_items = [('サービス一覧', 'service/'), (s['name'], pg.path)]
    head = page_head(pg, crumb_items, s['en'], s['name'], s['summary'], catch=s['catch'], vt=f"{s['stage']} · {s['stage_en'].upper()}",
                     photo=(s['mv_ph'], [('図番', s['sheet']), ('件名', s['name']), ('責任者', CO['name'])], lead(s['slug'])), cls=f'verb-{v}')
    inpage = ('<nav class="inpage" aria-label="ページ内"><div class="w"><ul>' + ''.join(
        f'<li><a href="#{i}">{t}</a></li>' for i, t in [('policy', 'Policy'), ('menu', 'Menu'), ('works', 'Works'), ('flow', 'Flow'), ('faq', 'Q&amp;A')]) + '</ul></div></nav>')

    policy = sec(f'''<div class="split"><div>{head2('Our Policy', 'ポリシー', 'policy-h')}
      <p class="policy">{a}<small>({aj})</small><span class="lt">&lt;</span>{b}<small>({bj})</small></p>
      <div class="prose">{''.join(f'<p>{p}</p>' for p in s['policy_text'])}</div></div>
      <div class="sticky">{ph(s['policy_ph'], 'tall', img='P-' + s['slug'])}</div></div>''', id_='policy', label='policy-h')

    concept = sec(f'''<span class="en">Service Concept</span><h2 class="vh">サービスコンセプト</h2>
      <div class="concept"><q>{s['concept']}</q><p class="measure">{s['concept_text']}</p></div>''', n=True)

    menu = sec(f'''{head2('Member / Menu', 'メンバー / メニュー', 'menu-h')}
      <div class="split r"><div><h3 class="h3">Members With a Mission</h3><p class="measure">{s['members']}</p></div><div>{ph(s['members_ph'], img='R-mem-' + s['slug'])}</div></div>
      <h3 class="h3" style="margin-top:48px">{s['menu_title']}</h3>
      <ul class="menu">{''.join(f'<li><h4 class="h3" style="font-size:17px">{t}</h4><p>{d}</p></li>' for t, d in s['menu'])}</ul>
      <h3 class="h3" style="margin-top:40px">{s['fields_title']}</h3>
      <ul class="tags">{''.join(f'<li>{f}</li>' for f in s['fields'])}</ul>''', id_='menu', label='menu-h')

    cases = ''.join(f'''<li><article class="case">{ph(s['works_ph'], tag='事例イメージ', img=CASE_IMG[s['slug']][i], sizes='(min-width: 1040px) 360px, 100vw')}<span class="num">CASE 0{i + 1}</span><h3>{t}</h3><p>{d}</p></article></li>''' for i, (t, d) in enumerate(s['cases']))
    note = s.get('cases_note', '')
    works = sec(f'''{head2('Project Work', 'プロジェクトワーク', 'works-h', '当社が手がけるプロジェクトの一例をご紹介します。')}
      <ul class="cards">{cases}</ul>
      <p class="note">実案件と確認できるまで、事例はすべて「事例イメージ」として表示しています。{('<br>' + note) if note else ''}</p>''', n=True, id_='works', label='works-h')

    flow = sec(f'''{head2('Service Flow', 'サービスフロー', 'flow-h')}
      <div class="split"><ol class="flow">{''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in s['flow'])}</ol>
      <div class="sticky">{ph(s['flow_ph'], 'tall', img='F-' + s['slug'])}</div></div>''', id_='flow', label='flow-h')

    faq_items = []
    for i, (q, ans, kind) in enumerate(s['faq']):
        extra = ''
        if kind == 'price':
            extra = f'<p class="note">価格は目安です。税込・税別の別と、いつ時点の目安かは{tbc()}です。</p>'
        elif kind == 'premium':
            extra = f'<p class="note">保険料の目安額は、取扱保険会社の確認後に掲載します。</p>'
        faq_items.append(f'<div><h3><button type="button" aria-expanded="false" aria-controls="a{i}" id="q{i}">{q}</button></h3>'
                         f'<div class="a" id="a{i}" role="region" aria-labelledby="q{i}" hidden><div><p>{ans}</p>{extra}</div></div></div>')
    faq = sec(f'''{head2('Q&amp;A', 'よくあるご質問', 'faq-h')}<div class="faq">{''.join(faq_items)}</div>''', n=True, id_='faq', label='faq-h')

    voices = ''.join(f'''<li><article class="voice"><div class="ill" style="color:var(--v)">{PERSON}</div><div><h3>「{t}」</h3><p>{d}</p><p class="who">{who}</p></div></article></li>''' for t, who, d in s['voices'])
    voice = sec(f'''{head2('Expert Voice', 'エキスパートの声', 'voice-h')}<ul class="cards c2">{voices}</ul>
      <p class="note">社員の顔写真は、書面での掲載同意をいただいてから掲載します。それまではイラストとイニシャルで表示しています。</p>''', label='voice-h')

    agency = ''
    if s['slug'] == 'insurance':
        agency = sec(f'''{head2('Agency Information', '代理店について', 'agency-h')}
          <div class="notice"><dl>
            <dt>取扱保険会社</dt><dd>{tbc()}</dd>
            <dt>代理店の種別(乗合/専属)</dt><dd>{tbc()}</dd>
            <dt>代理店登録</dt><dd>{tbc()}</dd>
            <dt>勧誘方針</dt><dd><a href="{pg.u('privacy/')}#solicit">保険募集に関する勧誘方針</a></dd>
          </dl></div>
          <p class="note">※個別の保険商品の詳細は、募集資料・重要事項説明書等を必ずご確認ください。このページの文面は、取扱保険会社の確認を経て公開します。</p>''', n=True, id_='agency', label='agency-h')

    related = sec(f'''{head2('Related Services', '住まいの一生と、ほかの事業', 'rel-h', 'どの段階のご相談も、窓口は同じです。')}{life_links(pg, s['slug'], '住まいの一生:ほかの事業')}''', n=not agency, label='rel-h')
    credsec = f'<section class="sec" aria-label="許認可・登録" style="padding-top:0;{"border-top:0" if not agency else ""}"><div class="w"><h2 class="h3">確認できる許認可・登録</h2>{cred()}</div></section>'

    body = head + inpage + policy + concept + menu + works + flow + faq + voice + agency + related + credsec + cta(pg, s['type'])
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(ans)}} for q, ans, _ in s['faq']]}
    return pg, doc(pg, f"{s['name']}|白川総合企画", s['catch'] + sentences(s['summary'], 110 - len(s['catch'])), body, 'service/', [crumb_ld(pg, crumb_items), faq_ld], f'verb-{v}')


# =====================================================================================
# B/D  Company landing and corporate pages
# =====================================================================================
def company():
    pg = Page('company/')
    cards = [('事業部', 'company/division/', '5つの事業部と、それぞれの専門性。', '社員の集合写真や現場・オフィスの風景', 'R-team'),
             ('トップメッセージ', 'company/message/', '代表取締役 関根 弘貴からのご挨拶と沿革。', '代表取締役', None),
             ('会社概要', 'company/overview/', '会社概要、許認可、所在地。2016年設立、東京・麻布台。', '本社所在地周辺またはオフィスビル外観', 'R-office')]
    lis = ''.join(f'<li><a href="{pg.u(p)}">{ph(ph_, img=im, sizes="(min-width: 1040px) 360px, 100vw")}<h3><span>{n}</span></h3><p>{d}</p></a></li>' for n, p, d, ph_, im in cards)
    body = (page_head(pg, [('企業情報', 'company/')], 'Company', '企業情報', '当社の企業情報についてご紹介します。トップメッセージや会社概要など、当社のことをより深くご理解いただける情報をご覧いただけます。',
                      photo=('社屋外観またはオフィス風景', [('図番', 'C-00'), ('件名', '企業情報'), ('責任者', CO['name'])], 'R-office')) +
            sec(f'<h2 class="vh">企業情報のページ</h2><ul class="cards cs">{lis}</ul>') +
            sec(f'{head2("Credentials", "確認できる許認可・登録", "cr-h")}{cred()}', n=True, label='cr-h') + cta(pg))
    return pg, doc(pg, '企業情報|白川総合企画', '白川総合企画の企業情報。事業部、トップメッセージ、会社概要をご覧いただけます。', body, 'company/', [crumb_ld(pg, [('企業情報', 'company/')])])


def division():
    pg = Page('company/division/')
    ci = [('企業情報', 'company/'), ('事業部', pg.path)]
    blocks = ''.join(f'''<article class="div-block verb-{s['verb']}" aria-labelledby="d-{s['slug']}">{ph(s['div_ph'], img=lead(s['slug']), sizes='(min-width: 1040px) 420px, 100vw')}<div>
        <span class="vt">{s['stage']} · {s['stage_en'].upper()}</span><h2 id="d-{s['slug']}">{s['name']}部</h2><span class="en">{s['div_en']}</span>
        <p class="catch">「{s['div_catch']}」</p><p>{s['div_text']}</p>
        <a class="lk" href="{pg.u('service/' + s['slug'] + '/')}">{s['name']}のサービスを見る</a></div></article>''' for s in SERVICES)
    body = (page_head(pg, ci, 'Business Division', '事業部', photo=('社員の集合写真や現場・オフィスの風景', [('図番', 'C-01'), ('件名', '事業部'), ('責任者', CO['name'])], 'R-team')) +
            sec(f'''{head2('Message', '専門家が集まり、一つの窓口で応える。', 'm-h')}<div class="prose">{''.join(f'<p>{p}</p>' for p in DIVISION_MESSAGE)}</div>''', label='m-h') +
            sec(f'{head2("Five Divisions", "5つの事業部", "d-h")}{blocks}', n=True, label='d-h') + cta(pg))
    return pg, doc(pg, '事業部|白川総合企画', '建築・土木、造園・外構、測量・地質調査、建築資材・住宅関連商品販売、保険代理店。白川総合企画の5つの事業部をご紹介します。', body, 'company/', [crumb_ld(pg, ci)])


def message():
    pg = Page('company/message/')
    ci = [('企業情報', 'company/'), ('トップメッセージ', pg.path)]
    hist = ''.join(f'<li><time datetime="{d}">{j}</time><span>{t}</span></li>' for d, j, t in HISTORY)
    body = (page_head(pg, ci, 'Top Message', 'トップメッセージ') +
            sec(f'''<div class="split"><div>{head2('Greetings', 'ご挨拶', 'g-h')}<div class="prose">{''.join(f'<p>{p}</p>' for p in GREETING)}</div>
              <p class="sign"><small>{CO['legal']}</small><span style="font-size:14px">代表取締役</span> <b>関根 弘貴</b></p></div>
              <div class="sticky">{ph('代表取締役 関根 弘貴', 'tall')}</div></div>''', label='g-h') +
            sec(f'{head2("History", "沿革", "h-h")}<ol class="history">{hist}</ol>', n=True, label='h-h') + cta(pg))
    return pg, doc(pg, 'トップメッセージ|白川総合企画', '代表取締役 関根 弘貴からのご挨拶。「暮らしのすべてに、責任を持つ」。白川総合企画の考え方と沿革。', body, 'company/', [crumb_ld(pg, ci)])


def overview():
    pg = Page('company/overview/')
    ci = [('企業情報', 'company/'), ('会社概要', pg.path)]
    map_q = 'https://www.google.com/maps/search/?api=1&query=' + '東京都港区麻布台三丁目5番5号'
    rows = [('会社名', CO['legal']), ('本社所在地', f"{CO['zip']}<br>{CO['addr']}"), ('代表者名', CO['rep']),
            ('TEL', f"{tel_html()}(受付時間:{CO['hours']})"), ('設立年月日', CO['founded']), ('資本金', CO['capital']),
            ('業種・業界', '建設業(建築・土木・造園・測量)、卸売・小売業、保険代理業'),
            ('事業内容', '<ul>' + ''.join(f'<li>{b}</li>' for b in BUSINESS) + '</ul>'),
            ('建設業許可', CO['licence']), ('建築士事務所登録', CO['arch']), ('保険代理店登録', CO['ins']),
            ('会社の特徴やビジョン', VISION)]
    table = '<table class="kv"><tbody>' + ''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows) + '</tbody></table>'
    body = (page_head(pg, ci, 'Company Overview', '会社概要', photo=('本社所在地周辺またはオフィスビル外観', [('図番', 'C-03'), ('件名', '会社概要'), ('責任者', CO['name'])], 'R-office')) +
            sec(f'{head2("Overview", "会社概要", "o-h")}{table}', label='o-h') +
            sec(f'''{head2('Access', 'アクセス', 'ac-h')}<div class="split"><div><p>{CO['zip']} {CO['addr']}</p>
              <p style="margin-top:8px">最寄駅:{tbc()}</p>
              <a class="lk" href="{map_q}" target="_blank" rel="noopener">Googleマップで開く(新しいタブ)</a></div>
              <div>{ph('地図(静的画像)', 'wide')}</div></div>''', n=True, label='ac-h') + cta(pg))
    return pg, doc(pg, '会社概要|白川総合企画', '株式会社白川総合企画の会社概要。所在地 東京都港区麻布台、代表取締役 関根 弘貴、設立 2016年5月11日。', body, 'company/', [crumb_ld(pg, ci)])


def recruit():
    pg = Page('recruit/')
    ci = [('採用情報', pg.path)]
    jobs = ''.join(f'''<div><h3><span>JOB 0{i + 1}</span>{t}</h3><table class="kv"><tbody>{''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows)}</tbody></table></div>''' for i, (t, rows) in enumerate(JOBS))
    ben = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in BENEFITS)
    body = (page_head(pg, ci, 'Recruit', '採用情報', catch='「建てる、彩る、支える」仕事で、あなたの力を活かしませんか。',
                      photo=('現場やオフィスで働くスタッフ(掲載同意あり)', [('図番', 'R-01'), ('件名', '採用情報'), ('責任者', CO['name'])], 'R-recruit')) +
            sec(f'''<div class="split"><div>{head2('Why Shirakawa', '住まいの総合力を、身につける。', 'why-h')}<div class="prose">{''.join(f'<p>{p}</p>' for p in WHY)}</div></div>
              <div>{ph('現場で活躍する若手スタッフ(掲載同意あり)', img='R-mem-construction')}</div></div>''', label='why-h') +
            sec(f'''{head2('Requirements', '募集要項', 'req-h')}<div class="jobs">{jobs}</div><p class="note">※募集状況・処遇の詳細はお問合せください。点線の項目は記載内容を確認中です。</p>''', n=True, label='req-h') +
            sec(f'''{head2('Benefit', '充実した働く環境・制度', 'ben-h', '社員一人ひとりがライフスタイルに合わせて長く活躍できるよう、働く環境づくりに取り組んでいます。')}
              <div class="split"><ul class="benefit" style="grid-template-columns:minmax(0,1fr)">{ben}</ul><div>{ph('研修風景や社内の交流風景', img='R-benefit')}</div></div>''', label='ben-h') +
            cta(pg, 'recruit', '成長できる環境が、ここにあります。', 'ご応募・お問合せは、お問合せフォームまたはお電話にて受け付けています。「まずは話を聞いてみたい」という段階でも歓迎します。', 'Entry'))
    return pg, doc(pg, '採用情報|白川総合企画', '「建てる、彩る、支える」仕事で、あなたの力を活かしませんか。施工管理・技術職、営業・企画職を募集しています。', body, 'recruit/', [crumb_ld(pg, ci)])


# =====================================================================================
# E  Contact form + thanks
# =====================================================================================
def contact():
    pg = Page('contact/')
    ci = [('お問合せ', pg.path)]
    radios = ''.join(f'<label><input type="radio" name="type" value="{v}" required aria-describedby="e-type">{l}</label>' for v, l in CONTACT_TYPES)

    def field(name, label, kind='text', req=False, auto='', help_='', extra=''):
        r = '<span class="req">必須</span>' if req else '<span class="opt">任意</span>'
        a = f' autocomplete="{auto}"' if auto else ''
        h = f'<p class="help" id="h-{name}">{help_}</p>' if help_ else ''
        desc = ' '.join(x for x in [f'h-{name}' if help_ else '', f'e-{name}' if req else ''] if x)
        d = f' aria-describedby="{desc}"' if desc else ''
        rq = ' required' if req else ''
        ctl = (f'<textarea id="f-{name}" name="{name}"{rq}{d}{extra}></textarea>' if kind == 'textarea'
               else f'<input type="{kind}" id="f-{name}" name="{name}"{a}{rq}{d}{extra}>')
        e = f'<p class="err" id="e-{name}" aria-live="polite"></p>' if req else ''
        return f'<div class="field"><label for="f-{name}">{label}{r}</label>{h}{ctl}{e}</div>'

    form = f'''<form class="form" id="contact-form" action="#" method="post" novalidate data-endpoint="" data-thanks="{pg.u('contact/thanks/')}">
      <p class="help"><span class="req" style="margin:0 4px 0 0">必須</span>の項目は必ずご入力ください。</p>
      <fieldset class="field"><legend>お問合せ種類<span class="req">必須</span></legend><div class="radios">{radios}</div><p class="err" id="e-type" aria-live="polite"></p></fieldset>
      {field('name', 'お名前', req=True, auto='name')}
      {field('kana', 'ふりがな', auto='off')}
      {field('company', '会社名(法人の方)', auto='organization')}
      {field('position', '部署・役職', auto='organization-title')}
      {field('tel', '電話番号', 'tel', True, 'tel', '日中にご連絡のつく番号をご入力ください。', ' inputmode="tel"')}
      {field('email', 'メールアドレス', 'email', True, 'email')}
      {field('address', 'ご住所(現地調査をご希望の場合)', auto='street-address')}
      {field('body', 'お問合せ内容の詳細', 'textarea', True, help_='ご相談の内容、ご希望の時期、ご予算などをご記入ください。決まっていない段階でも構いません。')}
      <div class="hp" aria-hidden="true"><label>このフィールドは空のままにしてください<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <div class="field"><div class="consent"><h2 class="h3" style="font-size:16px">個人情報の取り扱いについて</h2>
        <p>当フォームでご入力いただいた個人情報は、お問合せへの回答およびご連絡のために利用し、それ以外の目的には利用いたしません。詳しくは「<a href="{pg.u('privacy/')}">プライバシーポリシー</a>」をご覧ください。</p></div>
        <label class="agree"><input type="checkbox" name="agree" value="yes" required aria-describedby="e-agree">個人情報保護方針に同意する<span class="req">必須</span></label>
        <p class="err" id="e-agree" aria-live="polite"></p></div>
      <div class="form-status" id="form-status" role="status" tabindex="-1" hidden></div>
      <div><button class="btn" type="submit" style="min-width:240px">送信する</button>
      <p class="note">※送信後、3営業日以内に返信がない場合は、恐れ入りますがお電話にてご連絡ください。</p></div>
    </form>'''
    body = (page_head(pg, ci, 'Contact', 'お問合せ', '建築・リフォーム工事のお見積り依頼、造園・外構のご相談、測量・地質調査のご依頼、資材・商品のご注文、保険のご相談、採用へのご応募など、どうぞお気軽にお問合せください。') +
            sec(f'''<div class="telbox"><span>お電話でのお問合せ</span><b>{tel_html()}</b><small>受付時間:{CO['hours']}(電話番号は仮のものです)</small></div>
              <h2 class="h2">フォームでのお問合せ</h2><p class="measure" style="margin-bottom:28px">以下の項目をご入力のうえ送信してください。担当者より折り返しご連絡いたします。</p>{form}'''))
    return pg, doc(pg, 'お問合せ|白川総合企画', '工事のお見積り、資材・商品のご相談、保険のご相談、採用へのご応募まで。白川総合企画へのお問合せはこちらから。', body, 'contact/', [crumb_ld(pg, ci)])


def thanks():
    pg = Page('contact/thanks/')
    ci = [('お問合せ', 'contact/'), ('送信完了', pg.path)]
    body = (page_head(pg, ci, 'Thank you', 'お問合せを受け付けました') +
            sec(f'''<div class="prose"><p>お問合せいただき、誠にありがとうございます。内容を確認のうえ、担当者より折り返しご連絡いたします。</p>
              <p>3営業日以内に返信がない場合は、恐れ入りますがお電話にてご連絡ください。</p></div>
              <div class="telbox" style="margin-top:32px"><span>お電話でのお問合せ</span><b>{tel_html()}</b><small>受付時間:{CO['hours']}</small></div>
              <a class="btn o" href="{pg.u('')}">トップページへ戻る</a>'''))
    html = doc(pg, '送信完了|白川総合企画', 'お問合せを受け付けました。', body, 'contact/', [crumb_ld(pg, ci)])
    return pg, html.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"')


# =====================================================================================
# F  Privacy policy
# =====================================================================================
def privacy():
    pg = Page('privacy/')
    ci = [('プライバシーポリシー', pg.path)]
    arts = []
    for i, (t, ps, extra) in enumerate(PRIVACY):
        x = ''
        if isinstance(extra, list):
            x = '<ul>' + ''.join(f'<li>{e}</li>' for e in extra) + '</ul>'
        elif extra == 'ADDRESS':
            x = f'<address>{CO["legal"]}<br>代表者:{CO["rep"]}<br>{CO["zip"]} {CO["addr"]}<br>TEL:{tel_html()}<br>受付時間:{CO["hours"]}</address>'
        arts.append(f'<h2>{i + 1}. {t}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) + x)
    body = (page_head(pg, ci, 'Privacy Policy', 'プライバシーポリシー') +
            sec(f'''<div class="legal"><p class="rev">制定日:平成28年6月11日 / 改定日:{tbc()}</p>
              <p>株式会社白川総合企画(以下「当社」といいます)は、お客様からお預かりする個人情報の重要性を認識し、個人情報の保護に関する法律および関連法令等を遵守するとともに、以下のとおりプライバシーポリシー(個人情報保護方針)を定め、個人情報の適切な取り扱いに努めます。</p>
              {''.join(arts)}
              <h2 id="solicit">保険募集に関する勧誘方針</h2>
              <p>当社は保険代理店として、金融サービスの提供及び利用環境の整備等に関する法律に基づく勧誘方針を定め、公表します。勧誘方針の本文は{tbc('取扱保険会社と確認中')}です。</p></div>'''))
    return pg, doc(pg, 'プライバシーポリシー|白川総合企画', '株式会社白川総合企画のプライバシーポリシー(個人情報保護方針)と、保険募集に関する勧誘方針。', body, '', [crumb_ld(pg, ci)])


# =====================================================================================
# A  Home: the 3D top page (artifact 白川総合企画|建てる、彩る、支える, kept in website/c-3d/).
#    The page is used as written; only its links are pointed at the real pages, a phone
#    menu is added, and the example projects are aligned with the manuscript's cases.
# =====================================================================================
HOME_SRC = ROOT / 'website' / 'c-3d' / 'index.html'


def home3d():
    pg = Page('')
    s = HOME_SRC.read_text(encoding='utf-8')
    U = pg.u

    def rep(old, new, count=1):
        nonlocal s
        n = s.count(old)
        assert n == count, f'expected {count} of {old[:60]!r}, found {n}'
        s = s.replace(old, new)

    def rep_re(pat, new):
        nonlocal s
        s, n = re.subn(pat, new, s, count=1, flags=re.S)
        assert n == 1, f'no match for {pat[:60]!r}'

    # icons: the site's logo-19 favicon set
    rep_re(r'<link rel="icon" href="data:[^"]*">',
           f'<link rel="icon" href="{pg.a("favicon.ico")}" sizes="48x48"><link rel="icon" href="{pg.a("favicon.svg")}" type="image/svg+xml">'
           f'<link rel="apple-touch-icon" href="{pg.a("apple-touch-icon.png")}"><link rel="manifest" href="{pg.a("site.webmanifest")}"><meta name="theme-color" content="#fffffc">')

    # header: site navigation, phone menu
    rep('<nav class="nav" aria-label="グローバル"><a href="#svc">サービス</a><a href="#about">私たちについて</a><a href="#co">企業概要</a><a href="#rec">採用情報</a></nav>',
        '<nav class="nav" aria-label="グローバル">' + ''.join(f'<a href="{U(p)}">{n}</a>' for n, p, _ in NAV) + '</nav>')
    drawer = ''.join(
        f'<li><a href="{U(p)}">{n}</a>' + ('<ul class="sub">' + ''.join(f'<li><a href="{U(kp)}">{kn}</a></li>' for kn, kp in kids if kp != p) + '</ul>' if kids else '') + '</li>'
        for n, p, kids in NAV)
    rep('<a class="btn" href="#ct">お問合せ</a>\n  </div>\n</header>',
        f'<a class="btn" href="{U("contact/")}">お問合せ</a>\n'
        '    <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="drawer"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span class="sr">メニュー</span></button>\n'
        f'  </div>\n  <div class="drawer" id="drawer" hidden><div class="w"><ul>{drawer}</ul>'
        f'<p class="call"><b>{CO["tel"]}</b><small>{CO["hours"]}(番号は仮)</small></p></div></div>\n</header>')
    rep('.sr { position: absolute;',
        '.menu-btn { display: none; }\n'
        '@media (max-width: 960px) { .menu-btn { display: inline-grid; place-items: center; width: 44px; height: 44px; border: 1.5px solid var(--kon); border-radius: 2px; background: #fff; color: var(--kon); cursor: pointer; } .hd > .w > .btn { display: none; } }\n'
        '.drawer { background: #fff; border-top: 1px solid var(--line); max-height: calc(100svh - 72px); overflow: auto; }\n'
        '.hd .drawer .w { display: block; min-height: 0; }\n'
        '.drawer ul { list-style: none; margin: 0; padding: 0; }\n'
        '.drawer > .w > ul > li { border-bottom: 1px solid var(--line); padding: 4px 0; }\n'
        '.drawer a { display: flex; align-items: center; min-height: 44px; text-decoration: none; font: 700 15px/1.3 var(--head); }\n'
        '.drawer .sub a { font-weight: 500; padding-left: 1em; min-height: 40px; }\n'
        '.drawer .call { padding: 14px 0 22px; } .drawer .call b { display: block; font: 700 22px/1.2 var(--body); color: var(--kon); } .drawer .call small { color: var(--mute); }\n'
        '.sr { position: absolute;')

    # stage card: links to each service page; the form link presets that service
    rep("window.SK_STAGES = S;", "window.SK_STAGES = S;\nconst SLUG = ['survey', 'construction', 'landscape', 'products', 'insurance'];")
    rep('<a href="#ct">フォームで相談 →</a>', f'<a href="{U("contact/")}" id="one-lk">フォームで相談 →</a>')
    rep('<a class="lk" href="#svc">この事業を見る →</a>`;',
        "<a class=\"lk\" href=\"service/${SLUG[i]}/index.html\">この事業を見る →</a>`;\n"
        "  document.getElementById('one-lk').href = 'contact/index.html?type=' + SLUG[i];")

    # company section: 企業情報 (site-wide label) and real pages
    rep('<h2 class="h2" data-r style="--d:1">企業概要</h2>', '<h2 class="h2" data-r style="--d:1">企業情報</h2>')
    rep('<a href="#co" data-r><h3><span>事業部', f'<a href="{U("company/division/")}" data-r><h3><span>事業部')
    rep('<a href="#co" data-r style="--d:1"><h3><span>トップメッセージ', f'<a href="{U("company/message/")}" data-r style="--d:1"><h3><span>トップメッセージ')
    rep('<a href="#co" data-r style="--d:2"><h3><span>会社概要', f'<a href="{U("company/overview/")}" data-r style="--d:2"><h3><span>会社概要')

    # example projects: the manuscript's cases (still labelled 事例イメージ), each linked to its service page
    picks = [('construction', 0), ('landscape', 1), ('insurance', 1)]
    C = [(BY[k]['cases'][i][0], f"{BY[k]['name']} · {BY[k]['cases'][i][1].split('。')[0]}。", f"service/{k}/index.html#works") for k, i in picks]
    for (old_t, old_m), (t, m, _) in zip([('木造2階建て住宅の新築', '戸建住宅 · 延床 約110㎡ · 約6か月'), ('店舗前の植栽とサイン', '店舗 · 約20㎡ · 約2週間'),
                                          ('台風被害後の修繕と保険請求', '戸建住宅 · 屋根・外壁 · 約1か月')], C):
        rep(f"['{old_t}', '{old_m}', ", f"['{t}', '{m}', ")
    rep("<a class=\"case\" href=\"#works\"", "<a class=\"case\" href=\"${LINKS[i]}\"")
    rep("document.getElementById('cases').innerHTML", "const LINKS = " + json.dumps([c[2] for c in C]) + ";\ndocument.getElementById('cases').innerHTML")

    # recruit, contact band, footer
    rep('<a class="btn" href="#rec">採用情報を見る', f'<a class="btn" href="{U("recruit/")}">採用情報を見る')
    rep('<a class="btn" href="#ct">フォームで相談する', f'<a class="btn" href="{U("contact/")}">フォームで相談する')
    col = lambda links: '<ul>' + ''.join(f'<li><a href="{U(p)}">{n}</a></li>' for n, p in links) + '</ul>'
    rep_re(r'<ul><li><a href="#svc">サービス</a></li>.*?</ul>\s*<ul>.*?</ul>',
           col([('サービス一覧', 'service/')] + [(x['name'], f"service/{x['slug']}/") for x in SERVICES]) + '\n    ' +
           col([('企業情報', 'company/'), ('事業部', 'company/division/'), ('トップメッセージ', 'company/message/'), ('会社概要', 'company/overview/'),
                ('採用情報', 'recruit/'), ('お問合せ', 'contact/'), ('プライバシーポリシー', 'privacy/')]))

    rep('<main id="top">', '<main id="main">')
    rep('<body>', '<body id="top">\n<a class="skip" href="#main">本文へ移動</a>')
    # menu script, and structured data
    rep('const hd = document.getElementById(\'hd\');',
        "const hd = document.getElementById('hd'), mb = document.getElementById('menu-btn'), dr = document.getElementById('drawer');\n"
        "mb.addEventListener('click', () => { const o = mb.getAttribute('aria-expanded') !== 'true'; mb.setAttribute('aria-expanded', o); dr.hidden = !o; hd.classList.toggle('open', o); hd.classList.toggle('s', o || scrollY > 40); });\n"
        "addEventListener('keydown', e => { if (e.key === 'Escape' && !dr.hidden) mb.click(); });")
    rep("hd.classList.toggle('s', scrollY > 40)", "hd.classList.toggle('s', scrollY > 40 || hd.classList.contains('open'))")
    ld = {'@context': 'https://schema.org', '@type': 'GeneralContractor', 'name': CO['legal'], 'alternateName': 'Shirakawa Sogo Kikaku Co., Ltd.',
          'slogan': '建てる、彩る、支える', 'foundingDate': '2016-05-11',
          'address': {'@type': 'PostalAddress', 'postalCode': '106-0041', 'addressRegion': '東京都', 'addressLocality': '港区',
                      'streetAddress': '麻布台三丁目5番5号 飯倉ヒルズ608号室', 'addressCountry': 'JP'}}
    rep('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>')
    assert 'href="#co"' not in s and 'href="#ct"' not in s and 'href="#svc"' not in s, 'unwired in-page link left'
    return pg, s


# =====================================================================================
def main():
    OUT.mkdir(exist_ok=True)
    for c in OUT.iterdir():  # empty the folder but keep it (a preview server may hold it open)
        shutil.rmtree(c) if c.is_dir() else c.unlink()
    (OUT / 'assets').mkdir()
    shutil.copytree(IMG_DIR, OUT / 'img')
    for f in (SRC / 'assets').iterdir():
        if f.suffix == '.js':
            (OUT / 'assets' / f.name).write_text(jp_punct(f.read_text(encoding='utf-8'), js=True), encoding='utf-8')
        else:
            shutil.copy2(f, OUT / 'assets' / f.name)
    for f in ['favicon.ico', 'favicon.svg', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'maskable-512.png']:
        shutil.copy2(LOGO_DIR / f, OUT / f)
    mf = json.loads((LOGO_DIR / 'site.webmanifest').read_text(encoding='utf-8'))
    mf['name'] = CO['legal']; mf['short_name'] = CO['name']; mf['start_url'] = './'
    for ic in mf['icons']:
        ic['src'] = ic['src'].lstrip('/')
    (OUT / 'site.webmanifest').write_text(json.dumps(mf, ensure_ascii=False, indent=2), encoding='utf-8')

    pages = [home3d(), service_index(), *[service(s) for s in SERVICES], company(), division(), message(), overview(),
             recruit(), contact(), thanks(), privacy()]
    for pg, html in pages:
        p = OUT / pg.path / 'index.html'
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(jp_punct(html), encoding='utf-8')
    print(f'built {len(pages)} pages -> {OUT}')


if __name__ == '__main__':
    main()
