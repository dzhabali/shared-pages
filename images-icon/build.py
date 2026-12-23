#!/usr/bin/env python3
"""Варианты иконки Images: SVG → img/<буква>.svg + страница «Стол». Запуск: python3 build.py"""
import os, shutil
H=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(H,'site'); D=os.path.expanduser('~/.claude/design/desk')
for f in('desk.css','desk.js'): shutil.copy(os.path.join(D,f),O)
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{b}</svg>'
# A — кадр и строка дневника; B — солнце дня над строкой времени; C — стопка дней; D — буква i из кадра; E — раскрытая страница; F — лента дня
I={
'A':('Кадр с подписью','Фото, а под ним строки дневника. Ровно то, что тебе понравилось.',
 '<rect width="1024" height="1024" fill="#fff"/><defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb36b"/><stop offset=".55" stop-color="#f0587a"/><stop offset="1" stop-color="#a51f6a"/></linearGradient><clipPath id="ac"><rect x="202" y="172" width="620" height="440" rx="72"/></clipPath></defs><g clip-path="url(#ac)"><rect x="202" y="172" width="620" height="440" fill="url(#a)"/><circle cx="636" cy="334" r="66" fill="#fff"/><path d="M202 560L388 372 540 520 642 432 822 590V612H202z" fill="#15151a"/></g><rect x="202" y="686" width="620" height="54" rx="27" fill="#15151a"/><rect x="202" y="796" width="390" height="54" rx="27" fill="#c9c9d2"/>'),
'B':('День по часам','Кадры стоят на линии дня, как на экране «День».',
 '<rect width="1024" height="1024" fill="#15151a"/><rect x="286" y="150" width="28" height="724" rx="14" fill="#4a4a55"/><circle cx="300" cy="286" r="50" fill="#ffb36b"/><rect x="418" y="186" width="430" height="200" rx="56" fill="#ffb36b"/><circle cx="300" cy="512" r="50" fill="#f0587a"/><rect x="418" y="412" width="330" height="200" rx="56" fill="#f0587a"/><circle cx="300" cy="738" r="50" fill="#fff"/><rect x="418" y="638" width="430" height="200" rx="56" fill="#fff"/>'),
'C':('Стопка дней','Дни лежат друг на друге, верхний — сегодня.',
 '<rect width="1024" height="1024" fill="#e0266a"/><rect x="296" y="180" width="432" height="300" rx="70" fill="#fff" opacity=".35"/><rect x="246" y="262" width="532" height="360" rx="78" fill="#fff" opacity=".6"/><rect x="192" y="362" width="640" height="464" rx="92" fill="#fff"/><circle cx="650" cy="510" r="56" fill="#ffb36b"/><path d="M262 742L414 566 536 690 610 620 762 742z" fill="#15151a"/>'),
'D':('Буква «i» из кадра','Самая простая, узнаётся в любом размере.',
 '<defs><linearGradient id="d" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb36b"/><stop offset="1" stop-color="#e0266a"/></linearGradient></defs><rect width="1024" height="1024" fill="url(#d)"/><circle cx="512" cy="270" r="92" fill="#fff"/><rect x="420" y="420" width="184" height="414" rx="72" fill="#fff"/>'),
'E':('Окно в день','Кадр как окно: внутри утро, а рамка — твой день.',
 '<rect width="1024" height="1024" fill="#f5f5f8"/><defs><linearGradient id="e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f4a9a"/><stop offset=".6" stop-color="#f0587a"/><stop offset="1" stop-color="#ffb36b"/></linearGradient><clipPath id="ec"><path d="M242 850V482a270 270 0 01540 0v368z"/></clipPath></defs><g clip-path="url(#ec)"><rect x="242" y="200" width="540" height="650" fill="url(#e)"/><circle cx="512" cy="640" r="112" fill="#fff"/><path d="M242 700h540v150H242z" fill="#15151a"/></g>')}
def card(k):
    t,d,b=I[k]; open(os.path.join(O,'img',k+'.svg'),'w').write(svg(b))
    return f'<button class="v" data-v="{k}" aria-pressed="false"><span class="tag">{k}{" · советую" if k=="A" else ""}</span><span class="ic"><img class="big" src="img/{k}.svg" alt=""><span class="sm"><img src="img/{k}.svg" alt=""><small>Images</small></span></span><span class="tx"><b>{t}</b>{d}</span></button>'
css='''.v{white-space:normal}.ic{display:flex;align-items:flex-end;justify-content:center;gap:20px;padding:14px 0 20px}.ic img{margin:0;border-radius:22.5%;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 6px 18px rgba(0,0,0,.12)}.ic .big{width:min(58%,190px)}.sm{display:grid;justify-items:center;gap:5px}.sm img{width:60px}.sm small{font-size:11.5px;color:var(--ink)}.tx{color:var(--ink2)}.tx b{display:block;color:var(--ink);font-weight:600;font-size:16px}.vars{grid-auto-flow:row;grid-template-columns:repeat(3,minmax(0,1fr))}@media(max-width:700px){.vars{grid-template-columns:1fr}}'''
open(os.path.join(O,'index.html'),'w').write(f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex, nofollow"><title>Иконка Images</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@300..800&family=JetBrains+Mono:wght@400;500&display=swap"><link rel="stylesheet" href="desk.css"><style>{css}</style></head><body>
<div class="lay"><main id="app" data-name="Иконка Images" data-key="images-icon"><p class="kick">Images · на согласование</p><h1>Иконка</h1>
<p class="lede">Нажми на ту, которую берём. Рядом — как она выглядит на экране айфона. Ответ сохраняется сам.</p>
<section class="sit" data-id="1"><h3><i>1</i>Какую берём<em></em></h3><div class="vars">{"".join(card(k) for k in I)}</div><textarea class="nt" rows="1" placeholder="Что поправить: цвет, форма, своя идея"></textarea></section>
</main><aside class="ans" id="ans"></aside></div><script src="desk.js"></script></body></html>''')
