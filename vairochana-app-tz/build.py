#!/usr/bin/env python3
"""ТЗ приложения Vairochana (фото поверх Immich): страница согласования в стиле «Стол».
Сборка: python3 build.py → site/index.html. Выкатка: publish.sh "<эта папка>/site" vairochana-app-tz "…"."""
import os, shutil
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, 'site')
D = os.path.expanduser('~/.claude/design/desk')
for f in ('desk.css', 'desk.js'): shutil.copy(os.path.join(D, f), OUT)

P = {'search': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/>', 'grid': '<path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/>',
     'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0013 0M12 18v3"/>', 'map': '<path d="M12 21s7-6.2 7-11.5A7 7 0 005 9.500C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.400"/>',
     'story': '<circle cx="12" cy="12" r="8.500" stroke-dasharray="6 3"/><path d="M12 8.500v7M8.500 12h7"/>', 'up': '<path d="M12 19V6M6.500 11L12 5.500 17.500 11"/>',
     'share': '<path d="M12 15V4M8 7.500L12 3.500l4 4M5 12v8h14v-8"/>', 'heart': '<path d="M12 20S4 15 4 9.200A4.200 4.200 0 0112 7a4.200 4.200 0 018 2.200C20 15 12 20 12 20z"/>', 'info': '<circle cx="12" cy="12" r="8.500"/><path d="M12 11v5M12 8v.1"/>',
     'back': '<path d="M15 5l-7 7 7 7"/>', 'check': '<path d="M5 12.500l4.500 4.500L19 7.500"/>', 'play': '<path d="M8 5l11 7-11 7z" fill="currentColor"/>', 'phone': '<rect x="7" y="3" width="10" height="18" rx="2.500"/>', 'chev': '<path d="M9 5l7 7-7 7"/>'}
def ic(n, s=1.6): return f'<svg style="width:{s}em;height:{s}em" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
def im(n, extra='', cls=''): return f'<i class="im {cls}" style="background-image:url(img/{n}.jpg)">{extra}</i>'
def vid(n, t): return im(n, f'<u>{t}</u>')
SB = '<div class="sb"><b>9:41</b><i></i><span></span></div>'
def tabs(items, on=0): return '<div class="tabs">' + ''.join(f'<span class="{"on" if k == on else ""}">{ic(i, 1.7)}<small>{t}</small></span>' for k, (i, t) in enumerate(items)) + '</div>'
T3 = [('grid', 'Лента'), ('search', 'Поиск'), ('story', 'Сторис')]
T4 = [('grid', 'Лента'), ('map', 'Карта'), ('search', 'Поиск'), ('story', 'Сторис')]
def scr(body, th='life', foot=''): return f'<div class="ph"><div class="scr {th}">{SB}<div class="bd">{body}</div>{foot}</div></div>'
def dayh(d, l): return f'<div class="dh"><b>{d}</b><span>{l}</span></div>'
def grid(cells, n=3): return f'<div class="gr" style="--n:{n}">{"".join(cells)}</div>'
def top(t, s=''): return f'<div class="tp"><b>{t}</b>{s}</div>'
OKUP = f'<span class="up">{ic("check", 1.1)} всё отправлено</span>'

def feed(th='life', foot=None):
    return scr(top('Декабрь', OKUP)
        + dayh('Воскресенье, 20', 'Озеро · прогулка 6 км · 1 встреча') + grid([im(128), vid(11, '0:42'), im(110), im(17), im(431), im(28)])
        + dayh('Суббота, 19', 'Старый город · кофе с друзьями') + grid([im(164), im(42), im(133), im(76), vid(57, '1:18'), im(63)])
        + dayh('Пятница, 18', 'Дом · 4 часа работы') + grid([im(180), im(225), im(292)]), th, foot if foot is not None else tabs(T3))
def covers():
    def c(n, d, l, k): return f'<div class="cv" style="background-image:url(img/{n}.jpg)"><em>{k}</em><b>{d}</b><span>{l}</span></div>'
    return scr(top('Декабрь', OKUP) + c('128', 'Воскресенье, 20', 'Озеро · прогулка 6 км', '34 кадра') + c('164', 'Суббота, 19', 'Старый город · кофе с друзьями', '21 кадр') + c('225', 'Пятница, 18', 'Дом · 4 часа работы', '6 кадров'), 'life', tabs(T3))
def dense():
    a = [128, 11, 110, 17, 431, 28, 164, 42, 133, 76, 57, 63, 180, 225, 292, 10, 15, 16, 29, 37, 39, 40, 49, 58, 82, 119, 312, 401, 429, 493, 128, 17, 10, 28, 76, 16]
    return scr(top('Декабрь 2026', OKUP) + grid([im(x) for x in a], 4) + '<div class="scrub"><b>2026</b><span>2025</span><span>2024</span><span>2020</span><span>2015</span><span>2010</span></div>', 'life', tabs(T3))
ROW = lambda i, a, b: f'<div class="rw">{ic(i, 1.5)}<div><b>{a}</b><span>{b}</span></div>{ic("chev", 1.1)}</div>'
def shot_a():
    return scr(f'<div class="nv">{ic("back")}<b>20 декабря, 15:20</b>{ic("share")}</div><i class="im big" style="background-image:url(img/128.jpg)"></i>'
        '<div class="acts"><span>' + ic('mic') + '<small>Слова</small></span><span>' + ic('story') + '<small>В сторис</small></span><span>' + ic('heart') + '<small>Избранное</small></span><span>' + ic('phone') + '<small>Оригинал</small></span></div>'
        '<div class="sec">Что было в это время</div>' + ROW('map', 'Озеро', 'прогулка 14:10–16:05, 6 км') + ROW('mic', 'Надиктовка в 15:31', '«Тихо, ни одного человека…»') + ROW('grid', 'Весь день 20 декабря', '34 кадра, 1 встреча, дневник'), 'life')
def shot_b():
    return scr(f'<i class="full" style="background-image:url(img/28-tall.jpg)"></i><div class="nv over">{ic("back")}<b>20 декабря, 15:20</b>{ic("info")}</div>'
        f'<div class="fbar"><span class="hint">Озеро · смахни вверх, чтобы увидеть день</span><div>{ic("share")}{ic("mic")}{ic("story")}{ic("heart")}</div></div>', 'night')
def nav_b(): return feed('life', f'<div class="fl"><span>{ic("search", 1.4)} Озеро, Ира, документ…</span><i>{ic("mic", 1.5)}</i></div>')
def nav_c(): return feed('life', tabs(T4))

def f_day():
    def l(t, a, b, x=''): return f'<div class="tl"><time>{t}</time><div><b>{a}</b><span>{b}</span>{x}</div></div>'
    return scr(f'<div class="nv">{ic("back")}<b>Воскресенье, 20 декабря</b>{ic("share")}</div>' + l('09:10', 'Дом', 'завтрак', grid([im(493), im(225), im(312)]))
        + l('11:00', 'Встреча', '48 минут · открыть итоги') + l('14:10', 'Озеро', 'прогулка, 6 км', grid([im(128), im(11), im(17), im(28), im(10), im(16)])) + l('15:31', 'Дневник', '«Тихо, ни одного человека…»') + l('17:20', 'Кофейня', '', grid([im(431), im(42), im(76)])), 'life')
def f_search():
    return scr(f'<div class="sf">{ic("search", 1.3)} красная чашка</div><div class="chips"><span class="on">Всё</span><span>Люди</span><span>Места</span><span>Видео</span><span>Скрины</span></div><div class="sec">Нашлось 12</div>'
        + grid([im(63), im(431), im(42), im(225), im(429), im(493)]) + '<div class="sec">Люди</div><div class="ppl">' + ''.join(f'<span><i>{a}</i><small>{b}</small></span>' for a, b in (('И', 'Ира'), ('М', 'Мама'), ('Д', 'Друзья'), ('+', 'Ещё'))) + '</div><div class="sec">Места</div>' + grid([im(49), im(29), im(164)]), 'life', tabs(T3, 1))
def f_person():
    return scr(f'<div class="nv">{ic("back")}<b>Ира</b>{ic("share")}</div><div class="ava">И</div><p class="ct">Кадры вместе, по годам</p><div class="yrs"><span class="on">2026</span><span>2025</span><span>2024</span><span>2023</span><span>2022</span></div>'
        + '<div class="sec">Озеро, декабрь</div>' + grid([im(128), im(11), im(17)]) + '<div class="sec">Море, август</div>' + grid([im(16), im(37), im(49), im(58), im(10), im(401)]), 'life')
def f_map():
    pin = lambda x, y, n, k: f'<i class="pin" style="left:{x}%;top:{y}%;background-image:url(img/{n}.jpg)"><u>{k}</u></i>'
    return scr('<div class="mp"><svg viewBox="0 0 390 700" preserveAspectRatio="none"><path d="M-10 180C90 150 120 260 210 240S330 130 400 160V-10H-10z" fill="#cfe6ee"/><path d="M-10 520C120 470 160 560 400 480" stroke="#fff" stroke-width="12" fill="none"/><path d="M120 720C150 520 80 380 260 200" stroke="#fff" stroke-width="8" fill="none"/><path d="M400 330C280 340 250 420 -10 380" stroke="#fff" stroke-width="6" fill="none"/><ellipse cx="300" cy="590" rx="80" ry="52" fill="#cfe3c6"/><ellipse cx="60" cy="300" rx="70" ry="46" fill="#cfe3c6"/></svg>'
        + pin(20, 22, 128, 34) + pin(58, 34, 164, 21) + pin(30, 52, 29, 118) + pin(64, 64, 49, 67) + '</div>' + '<div class="sheet"><b>Озеро</b><span>34 кадра, 3 дня</span>' + grid([im(128), im(11), im(17), im(28)], 4) + '</div>', 'life mapy')
def f_words():
    return scr(f'<div class="nv">{ic("back")}<b>Серия · 3 кадра</b><span class="ac">Готово</span></div>' + grid([im(128), im(17), im(431)]) + '<div class="wave">' + ''.join(f'<i style="height:{h}%"></i>' for h in (20, 45, 80, 60, 95, 40, 70, 30, 85, 55, 100, 65, 35, 75, 50, 25, 60, 90, 45, 20)) + '</div><p class="ct">0:14 · говорю</p>'
        '<div class="qt">«Вышли к озеру на час, а просидели до темноты. Телефон достал только ради этого кадра.»</div><div class="tg2"><span class="on">В описание кадра</span><span class="on">В сторис</span><span>В дневник Life</span></div>' + f'<div class="rec">{ic("mic", 2.2)}</div>', 'life')
def f_send():
    r = lambda n, a, b, w: f'<div class="sr"><i class="im" style="background-image:url(img/{n}.jpg)"></i><div><b>{a}</b><span>{b}</span><em><s style="width:{w}%"></s></em></div></div>'
    return scr(f'<div class="nv">{ic("back")}<b>Отправка</b><i></i></div><div class="big3"><b>Осталось 3</b><span>Можно закрыть приложение</span></div>' + r(57, 'Видео, 1:18', 'отправляю · 62%', 62) + r(11, 'Видео, 0:42', 'ждёт Wi-Fi', 0) + r(110, 'Фото', 'сжимаю на сервере', 100)
        + '<div class="sec">Сегодня сохранено</div><div class="st"><span><b>41</b>кадр</span><span><b>214 МБ</b>было</span><span><b>92 МБ</b>стало</span></div>' + ROW('check', 'Проверено в архиве', '41 из 41, последняя сверка 9:38'), 'life')
def f_free():
    return scr(f'<div class="nv">{ic("back")}<b>Место на телефоне</b><i></i></div><div class="big3"><b>8,4 ГБ</b><span>можно освободить</span></div>' + ROW('play', '32 видео', '6,9 ГБ, старше 30 дней') + ROW('grid', '410 фото', '1,5 ГБ, старше 30 дней') + '<div class="sec">Останутся на телефоне</div>' + ROW('heart', 'Избранное', '57 кадров') + ROW('up', 'Ещё не в архиве', '3 кадра')
        + '<div class="cta">Удалить с телефона</div><p class="ct">Каждый кадр уже проверен в архиве.<br>Айфон ещё раз спросит подтверждение.</p>', 'life')
def f_shots():
    d = lambda h, c: '<i class="doc">' + f'<s style="background:{c}"></s>' + ''.join(f'<s style="width:{w}%"></s>' for w in h) + '</i>'
    return scr(top('Скриншоты', '<span class="up">не в ленте</span>') + '<div class="chips"><span class="on">Все</span><span>Чеки</span><span>Переписка</span><span>Документы</span></div><div class="sec">Сегодня</div><div class="gr doc3">'
        + d((90, 70, 80, 40), '#2f6bff') + d((60, 90, 50, 80), '#17a34a') + d((80, 80, 60), '#ff7a1a') + '</div><div class="sec">Вчера</div><div class="gr doc3">' + d((70, 90, 60), '#7c4dff') + d((90, 50, 80, 60), '#ff4f8b') + d((60, 70, 90), '#00a3c4') + '</div>', 'life', tabs(T3, 1))

n = 0
def sit(title, opts, why=''):
    global n; n += 1
    v = ''.join(f'<button class="v" data-v="{k}" aria-pressed="false"><span class="tag">{n}{k}{" · советую" if rec else ""}</span>{mock}<span class="tx"><b>{t}</b>{d}</span></button>' for k, (t, d, mock, rec) in zip('ABCD', opts))
    w = f'<p class="why">{why}</p>' if why else ''
    return f'<section class="sit" data-id="{n}"><h3><i>{n}</i><span>{title}</span><em></em></h3>{w}<div class="vars">{v}</div><textarea class="nt" rows="1" placeholder="Правка или своя мысль к пункту {n}"></textarea></section>'
def fr(i, t, d, m): return f'<div class="f" data-id="{i}">{m}<div class="cap"><b>{t}</b><span>{d}</span><div class="tg"><button class="ok">Ок</button><button class="fx">Править</button></div><textarea class="nt" rows="1" placeholder="Что поправить"></textarea></div></div>'

look = ''.join([
 sit('Каким будет приложение на телефоне', [
   ('«Вайрочана» вырастает', 'То же приложение и та же иконка. Сторис становится одной из вкладок.', '', 1),
   ('Новое имя и иконка', 'Код тот же, а «Вайрочана» остаётся вкладкой внутри. Имя напиши ниже.', '', 0),
   ('Два приложения', 'Фото отдельно, сторис отдельно. Чинить и обновлять придётся оба.', '', 0)], 'Ты сказал сначала «отдельно», потом «давай Вайрочану». Закрепим одно.'),
 sit('Стиль', [
   ('Белый, как Life', 'Фото — единственный цвет на экране.', feed('life'), 1),
   ('Ночное стекло', 'Как «Вайрочана» сейчас: тёмный фон, мята.', feed('night'), 0),
   ('Лес', 'Тёмная зелёная тема Life.', feed('wood'), 0)], 'Экран один и тот же, меняется только вид.'),
 sit('Главная лента', [
   ('Дни с подписью', 'Над кадрами — где ты был и что делал. Подпись приходит из Life.', feed('life'), 1),
   ('Обложки дней', 'Один большой кадр на день. Красиво, но листать дольше.', covers(), 0),
   ('Сплошная сетка', 'Максимум кадров, справа годы. Ближе всего к «Фото» на айфоне.', dense(), 0)]),
 sit('Открытый кадр', [
   ('Кадр, под ним день', 'Сразу видно, что было в эту минуту: место, надиктовка, встреча.', shot_a(), 1),
   ('Кадр на весь экран', 'Ничего лишнего. День открывается, если смахнуть вверх.', shot_b(), 0)]),
 sit('Низ экрана', [
   ('Три вкладки', 'Лента, Поиск, Сторис. Карта живёт внутри поиска.', feed('life', tabs(T3)), 1),
   ('Одна строка', 'Поиск словами или голосом. Сторис — кнопкой на кадре.', nav_b(), 0),
   ('Четыре вкладки', 'Карта отдельной вкладкой.', nav_c(), 0)])])
frames = ''.join([
 fr('День', 'День', 'Фото стоят на своих местах между встречами, прогулками и дневником. Данные берутся из Life.', f_day()),
 fr('Поиск', 'Поиск', 'Своими словами, по людям и местам. Распознаёт Immich. Он понимает английский, поэтому русские запросы приложение переведёт само.', f_search()),
 fr('Человек', 'Человек', 'Все кадры с человеком по годам и поездкам.', f_person()),
 fr('Карта', 'Карта', 'Кадры на карте, нажатие открывает место.', f_map()),
 fr('Слова', 'Слова к кадру', 'То, что «Вайрочана» умеет сейчас, плюс отправка в дневник Life.', f_words()),
 fr('Отправка', 'Отправка', 'Что ушло, что ждёт, сколько было и стало. Обычно сюда заходить не нужно.', f_send()),
 fr('Место', 'Место на телефоне', 'Удаляет с айфона только то, что проверено в архиве.', f_free()),
 fr('Скриншоты', 'Скриншоты', 'Своя полка, чтобы не мешались среди фото.', f_shots())])
func = ''.join([
 sit('Где сжимать', [
   ('На Mac mini', 'Телефон просто отправляет файл, дальше он не участвует. Работает и при закрытом приложении. Минус: по сети уходит полный размер.', '', 1),
   ('На айфоне', 'По сети уходит уже сжатое. Минус: пока приложение свёрнуто, айфон может оборвать сжатие видео. Надёжно — только с открытым приложением.', '', 0),
   ('Пополам', 'Фото сжимает айфон, видео — Mac mini. Сети нужно чуть меньше, а следить надо за двумя путями.', '', 0)], 'Раньше я говорил, что сжимать надо в айфоне. Проверил и передумал: со своей отправкой можно и на сервере, повторной заливки не будет.'),
 sit('Насколько сжимать видео', [
   ('Заметно меньше', '1080p, около 31 МБ за минуту. На твоём ролике вышло 40 МБ вместо 91, по замеру картинка почти не отличается.', '', 1),
   ('Сильно меньше', '1080p, около 20 МБ за минуту. На воде, листве и быстром движении потери могут быть видны.', '', 0),
   ('Только длинные', 'Ролики короче минуты остаются как есть, остальные — по варианту A.', '', 0)], 'Фото в любом варианте — 12 мегапикселей: 0,5–0,8 МБ вместо 1,1–2,6 МБ.'),
 sit('Живые фото', [
   ('Оставить движение, сжать', 'Кадр по-прежнему оживает, если его зажать.', '', 0),
   ('Только у избранных', 'Отметил сердечком — движение осталось. У остальных хранится один кадр.', '', 1),
   ('Не хранить движение', 'Самый лёгкий архив. Вернуть движение потом нельзя.', '', 0)], 'С октября движение живых фото заняло 4,1 ГБ. Сами фото — 3,2 ГБ.'),
 sit('Скриншоты', [
   ('Отдельная полка', 'В архиве есть, в ленте не видны. Я по-прежнему смогу их брать, когда ты просишь.', '', 1),
   ('Вместе с фото', 'Как сейчас в Immich.', '', 0),
   ('Не отправлять', 'Останутся только на телефоне. «Посмотри мой скрин» работать перестанет.', '', 0)], 'С октября их 393.'),
 sit('По какой сети отправлять', [
   ('Фото сразу, видео по Wi-Fi', 'Фото в архиве через минуту. Видео ждёт дома.', '', 1),
   ('Всё сразу', 'И по мобильному интернету. Гигабайтное видео съест гигабайт.', '', 0),
   ('Всё по Wi-Fi', 'Мобильный интернет не тратится совсем.', '', 0)]),
 sit('Съёмка под монтаж', [
   ('Кнопка «Оригинал»', 'На кадре или на серии. Файл хранится без сжатия.', '', 1),
   ('Альбом «Монтаж»', 'Всё, что положишь в этот альбом на айфоне, хранится без сжатия.', '', 0),
   ('И кнопка, и альбом', 'Удобно, но правил больше.', '', 0)]),
 sit('Место на айфоне', [
   ('Кнопка, когда захочешь', 'Экран «Место на телефоне» всегда под рукой, сам он не напоминает.', '', 0),
   ('Кнопка и напоминание', 'Раз в месяц приложение скажет, сколько можно освободить.', '', 1),
   ('Не нужно', 'С телефона удаляешь сам, как сейчас.', '', 0)], 'Удалить молча айфон не даст: он всегда спросит подтверждение.'),
 sit('Старый архив', [
   ('Не трогать', 'Сжимаем только новое. Места на большом диске хватает: свободно 2,2 ТБ.', '', 1),
   ('Сжать самые тяжёлые видео', '552 файла больше 100 МБ, вместе 152 ГБ. Отдельной задачей после запуска.', '', 0),
   ('Сжать всё', '134 тысячи файлов. Выигрыш небольшой: большинство фото и так меньше 3 МБ.', '', 0)]),
 sit('Ира', [
   ('Сначала только ты', 'Её отправка кадров для сторис остаётся как есть. Фотоархив ей — когда обкатаем на тебе.', '', 1),
   ('Сразу вдвоём', 'Каждый видит свой архив. Первая версия выйдет позже.', '', 0)]),
 sit('Порядок', [
   ('Сначала отправка, потом лента', 'Самое рискованное проверяем первым. Две недели Immich на телефоне работает рядом.', '', 1),
   ('Сначала лента', 'Быстрее увидишь новое приложение. Отправляет пока Immich, без сжатия.', '', 0),
   ('Всё одной версией', 'Ждать дольше, ошибки искать труднее.', '', 0)])])

css = open(os.path.join(H, 'mock.css')).read()
html = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow"><title>Vairochana: ТЗ приложения</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@300..800&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="desk.css"><style>{css}</style></head><body>
<div class="lay"><main id="app" data-name="ТЗ Vairochana" data-frames="Экраны" data-key="vairochana-app-tz">
<p class="kick">Техническое задание · на согласование</p><h1>Vairochana: свои фото вместо Immich на телефоне</h1>
<p class="lede">Нажми на вариант, который берём. Там, где у меня есть мнение, стоит «советую». Правки пиши под вариантами. Ответ сохраняется сам.</p>
<div class="ctx"><div><span>Зачем</span><b>Фото сжимаются сами</b>Снял и забыл. Отдельно ничего пережимать не нужно.</div><div><span>Чем отличается</span><b>Кадр знает свой день</b>Рядом с фото видно место, встречу и дневник из Life.</div><div><span>Что внутри</span><b>Immich остаётся складом</b>Хранит, узнаёт лица, ищет. На телефоне его больше нет.</div><div><span>Чего не делаем</span><b>Редактор и общие альбомы</b>Править кадры удобнее в «Фото» на айфоне. Альбомы — позже, если понадобятся.</div></div>
<h2>Как выглядит</h2><p>Снимки и подписи в макетах условные, это не твой архив.</p>{look}
<h2>Остальные экраны</h2><p>По умолчанию экран принят. Нажми «Править» там, где не так.</p><div class="frames">{frames}</div>
<h2>Как работает</h2><p>Цифры — из твоего архива на 23 декабря 2026.</p>{func}
<h2>Чтобы ничего не потерять</h2><p>Это условия, без них приложение не выпускаю.</p>
<ol class="rules"><li><b>Сохранено — значит проверено.</b> Галочка появляется, когда файл лежит в архиве и открывается, а не когда ушёл с телефона.</li><li><b>Оригинал ждёт 30 дней.</b> После сжатия полный файл ещё месяц хранится на сервере. Потом удаляется.</li><li><b>С телефона ничего не пропадает само.</b> Удаляешь только ты, и только проверенное.</li><li><b>Две недели рядом с Immich.</b> Сжатые копии идут в отдельный пробный архив, я каждый день сверяю их с твоим основным.</li><li><b>Застряло — скажу.</b> Кадр не ушёл за сутки: число на иконке и сообщение от Меру.</li></ol>
<h2>Что дальше</h2><p>После твоих отметок соберу итоговое ТЗ, по нему — план работ. Программировать начну, когда утвердишь план.</p>
</main><aside class="ans" id="ans"></aside></div><script src="desk.js"></script></body></html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(html); print('ok', n, 'пунктов')
