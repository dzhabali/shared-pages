"""Страница «Images на Маке: редизайн» (стиль «Стол»). python3 build.py → site/*.html; снимки макетов — shots.js (Playwright)"""
import json
from pathlib import Path
R=Path(__file__).parent; S=R/'site'; AR=json.loads((R/'meta.json').read_text())
HEAD='<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>%s</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@300..800&display=swap"><link rel="stylesheet" href="mock.css"></head><body class="%s">'
im=lambda k,c='',a='':f'<img class="{c}" src="img/{k}.jpg" alt="" {a}>'
TABS=['Лента','Созвоны','Поиск','Сторис']
IC={'cal':'<svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>','gear':'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.2 2.2M16.2 16.2l2.2 2.2M18.4 5.6l-2.2 2.2M7.8 16.2l-2.2 2.2"/></svg>','bell':'<svg viewBox="0 0 24 24"><path d="M6 17V11a6 6 0 0 1 12 0v6l1.5 1.5h-15zM10 21h4"/></svg>',
 'feed':'<svg viewBox="0 0 24 24"><rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/></svg>','clock':'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/></svg>','cam':'<svg viewBox="0 0 24 24"><rect x="3" y="7" width="12" height="10" rx="2.5"/><path d="M15 11l6-3v8l-6-3"/></svg>','find':'<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/></svg>','story':'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8" stroke-dasharray="4 3"/><circle cx="12" cy="12" r="3.5"/></svg>'}
LIGHTS='<span class="tl"><i></i><i></i><i></i></span>'
tabs='<nav class="tabs">'+''.join(f'<b class="{"on" if i==0 else ""}">{t}</b>' for i,t in enumerate(TABS))+'</nav>'
tools=f'<span class="tools"><u>Выбрать</u>{IC["cal"]}{IC["gear"]}</span>'
Y=[('2025','1 год назад','25-1','Графеншлаг, Австрия'),('2024','2 года назад','24-0','Вена, вечером'),('2023','3 года назад','23-8','Горы, Грюнбах-ам-Шнееберг'),('2021','5 лет назад','21-5','Киев, примерка очков'),('2020','6 лет назад','20-4','Киев, перед Новым годом'),('2019','7 лет назад','19-5','Киев, пирожные'),('2017','9 лет назад','17-0','Киев')]
D=[('Среда, 30 декабря','Вена · недельный круг',['1230-01'],0),
   ('Вторник, 29 декабря','Вена · магазины',['1229-01','1229-04','1229-08','1229-11'],7),
   ('Понедельник, 28 декабря','Дом · чай',['1228-12','1228-13','1228-01'],8),
   ('Воскресенье, 27 декабря','Чайфай у Беляевых',['1227-06','1227-02','1227-04','1227-25'],6),
   ('Пятница, 25 декабря','Рождество дома',['1225-34','1225-33','1225-32'],10),
   ('Среда, 23 декабря','Гуанинь · полнолуние',['1223-00','1223-05','1223-09','1223-11','1223-14','1223-02'],5)]
fold=lambda n:f'<span class="fold"><i></i><i></i><i></i>Экраны и созвоны · {n}</span>' if n else ''
# --- блоки
def yA():
    big=Y[2]
    return f'<section class="ya" id="years"><div class="cover">{im("23-5")}<div class="t"><small>В этот день · {big[1]}</small><h1>30 декабря 2023</h1><p>Горы под Веной, Мизенбах. 16 кадров за день</p></div><span class="all">Все годы · 7</span></div><div class="side">'+''.join(f'<div class="yc">{im(k)}<b>{y}</b><span>{c}</span></div>' for y,_,k,c in (Y[0],Y[1],Y[3],Y[5]))+'</div></section>'
def yB():
    return '<section class="yb" id="years"><h3>В этот день</h3><div class="row">'+''.join(f'<div class="yc">{im(k)}<div><b>{y}</b><span>{c}</span></div></div>' for y,_,k,c in Y)+'</div></section>'
def yC():
    return f'<section class="yc3" id="years">{im("23-6","bg")}<div class="in"><div><small>В этот день</small><h1>30 декабря</h1><p>3 года назад · горы под Веной</p></div><div class="trio">{im("23-12")}{im("23-8")}{im("23-3")}</div></div><div class="film">'+''.join(f'<div class="{"on" if y=="2023" else ""}">{im(k)}<b>{y}</b></div>' for y,_,k,_ in Y)+'</div></section>'
def dA():
    o=''
    for t,c,p,n in D:
        o+=f'<section class="day"><header><h2>{t.split(", ")[1]}</h2><p>{t.split(", ")[0]} · {c}</p>{fold(n)}</header><div class="just">'+''.join(f'<i style="aspect-ratio:{AR[k]}">{im(k)}</i>' for k in p)+'</div></section>'
    return o
def dB():
    return ''.join(f'<section class="day"><header><h2>{t}</h2><p>{c}</p>{fold(n)}</header><div class="sq">'+''.join(im(k) for k in p)+'</div></section>' for t,c,p,n in D)
def dC():
    o=''
    for t,c,p,n in D:
        o+=f'<section class="day n{min(len(p),5)}"><header><h2>{t.split(", ")[1]}</h2><p>{t.split(", ")[0]}</p><p>{c}</p>{fold(n)}</header><div class="mos">'+''.join(im(k) for k in p[:5])+'</div></section>'
    return o
A=HEAD%('Макет А','a')+f'<div class="bar">{LIGHTS}<em>Images</em>{tabs}{tools}</div><main>{yA()}{dA()}</main></body></html>'
side=''.join(f'<a class="{"on" if i==0 else ""}">{IC[k]}{t}</a>' for i,(k,t) in enumerate([('feed','Лента'),('clock','В этот день'),('cam','Созвоны'),('story','Сторис'),('bell','Готовое')]))
B=HEAD%('Макет Б','b')+f'<aside>{LIGHTS}<div class="srch">{IC["find"]}Поиск</div>{side}<h6>Люди</h6><a>{im("1225-34","av")}Ира</a><a>{im("1223-11","av")}Я</a><a>{im("1227-02","av")}Я + Ира</a><h6>Годы</h6>'+''.join(f'<a class="yr">{y}</a>' for y in range(2026,2016,-1))+f'</aside><div class="pane"><div class="bar"><em>Декабрь 2026</em><span class="zoom"><i></i></span>{tools}</div><main>{yB()}{dB()}</main></div></body></html>'
C=HEAD%('Макет В','c')+f'<div class="bar">{LIGHTS}<em>Images</em>{tabs}{tools}</div><main>{yC()}{dC()}</main></body></html>'
for n,h in zip('abc',(A,B,C)): (S/f'mock-{n}.html').write_text(h)
# --- страница выбора
def v(l,tag,img,txt,more=''): return f'<button class="v" data-v="{l}" aria-pressed="false"><span class="tag">{tag}</span><img src="img/{img}.jpg" alt="" loading="lazy">{txt}</button>'
def sit(n,t,cls,vs,ph): return f'<section class="sit" data-id="{n}"><h3><i>{n}</i>{t}<em></em></h3><div class="vars {cls}">{"".join(vs)}</div><textarea class="nt" rows="1" placeholder="{ph}"></textarea></section>'
one=lambda l,tag,n,txt:f'<div class="one">{v(l,tag,"win-"+n,txt)}<a class="live" href="mock-{n}.html" target="_blank">Открыть макет живьём, его можно листать</a></div>'
CSS='.vars.st{grid-auto-flow:row;gap:26px}.vars.three{gap:14px}.one .live{display:inline-block;margin:10px 4px 0;color:var(--ok);font-weight:500;font-size:15px}.one .v b{font-size:19px;font-weight:600}.v img{border:1px solid #e4e4de}.do{background:#fff;border-radius:16px;padding:6px 22px;margin-top:14px}.do div{padding:14px 0;border-bottom:1px solid #e6e6e2;line-height:1.5}.do div:last-child{border:0}.do b{display:block;font-weight:600}'
page=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex, nofollow"><title>Images на Маке: редизайн</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@300..800&family=JetBrains+Mono:wght@400;500&display=swap"><link rel="stylesheet" href="desk.css"><style>{CSS}</style></head><body>
<div class="lay"><main id="app" data-name="Images на Маке: редизайн" data-frames="" data-key="images-mac-design-1">
<p class="kick">Images · Mac · 30 декабря 2026</p><h1>Images на Маке: три варианта</h1>
<p class="lede">Нажми на вариант, который нравится. Детали можно взять из разных: окно из одного, «В этот день» из другого. Ответ сохраняется сам, потом напиши в чат «готово».</p>
<h2>Окно целиком</h2><p>Макеты собраны на твоих кадрах.</p>
{sit(1,'Каким будет окно','st',[one('А · Журнал','А · Журнал','a','<b>Светлый, просторный.</b> Крупная обложка года, большие даты, снимки не обрезаются. Меньше кадров на экране, зато каждый видно.'),one('Б · Боковая панель','Б · Боковая панель','b','<b>Как настоящее приложение Мака.</b> Слева разделы, люди и годы: в любой год одно нажатие. Больше всего кадров на экране.'),one('В · Кинозал','В · Кинозал','c','<b>Тёмный.</b> Фотографии светятся, годы переключаются плёнкой внизу обложки. Самый эффектный, но не похож на айфон и Life: там всё белое.')],'Правка к окну')}
<h2>Детали</h2><p>Если нравится всё из одного окна, этот раздел можно пропустить.</p>
{sit(2,'«В этот день»','three',[v('А · Обложка','А · Обложка','y-a','Один год крупно, остальные рядом.'),v('Б · Большие карточки','Б · Большие карточки','y-b','Ряд, как сейчас, но карточки почти вдвое крупнее.'),v('В · Плёнка','В · Плёнка','y-c','Три кадра одного года, внизу лента лет.')],'Правка к «В этот день»')}
{sit(3,'Снимки дня','three',[v('А · Без обрезки','А · Без обрезки','d-a','Ряды одной высоты, кадр виден целиком.'),v('Б · Квадраты','Б · Квадраты','d-b','Ровная сетка с воздухом и скруглением.'),v('В · Один крупный','В · Один крупный','d-c','Главный кадр дня большой, остальные рядом.')],'Правка к снимкам')}
<section class="sit" data-id="4"><h3><i>4</i>Скриншоты и созвоны в ленте<em></em></h3><div class="vars"><div class="v now"><span class="tag">Сейчас</span>Стоят плитками вперемешку с фотографиями и занимают половину дня.</div><button class="v" data-v="А · Свернуть" aria-pressed="false"><span class="tag">А · Свернуть · советую</span>На Маке собраны в одну строчку «Экраны и созвоны · 7» у даты. Нажал — раскрылись. Так и нарисовано в макетах.</button><button class="v" data-v="Б · Оставить" aria-pressed="false"><span class="tag">Б · Оставить</span>Как сейчас, в общей ленте.</button></div><textarea class="nt" rows="1" placeholder="Правка к скриншотам"></textarea></section>
<h2>Сделаю в любом варианте</h2><p>Это ошибки, а не вопрос вкуса.</p>
<div class="do"><div><b>На обложку года — только живые фотографии</b>Сейчас туда попадают письма, документы и снимок банковского перевода, хотя в тот же день есть хорошие кадры.</div><div><b>Подписи человеческие</b>Вместо обрывков адресов, номеров и планов — место или твоя фраза из дневника. Нет нормальной — только год.</div><div><b>Размер под окно</b>Карточки растут вместе с окном, а не остаются размером с айфонные.</div></div>
<p class="foot">Айфон не меняется: редизайн только для Мака. Число скриншотов у дат в макетах примерное. В макетах кнопки не работают, листать можно.</p>
</main><aside class="ans" id="ans"></aside></div><script src="desk.js"></script></body></html>'''
(S/'index.html').write_text(page)
