"""Страница «Что добавить в Images» (стиль «Стол»). python3 build.py → site/index.html"""
from html import escape as e
from pathlib import Path
# (заголовок, у кого есть, как сделаем, цена и оговорки, советую)
G = [
 ('Редактор', 'Нажал «Править» под фото. Исходник остаётся всегда.', [
  ('Улучшить одной кнопкой', 'Google Photos, Apple «Фото»', 'Свет, цвет и тени подтягиваются сами, палец на фото показывает «до». Считает сам айфон, фото никуда не уходит.', 'Бесплатно. Кнопку «Авто» из «Фото» Apple не отдаёт, результат будет похож, но не один в один.', 1),
  ('Обрезка и цвет', 'Google Photos, Apple «Фото»', 'Кадр под сторис 9:16 и под пост 4:5, выравнивание горизонта, яркость, тени, теплота, резкость. Настройку одного фото можно перенести на всю серию.', 'Бесплатно, на айфоне.', 1),
  ('Правка словами', 'Google Photos: Help me edit', 'Сказал «убери пакет слева» или «убери людей сзади», через несколько секунд видишь «до» и «после». Меняем только этот участок, лицо и остальное берём из твоего снимка.', 'Нейросеть Nano Banana 3, около 3–5 центов за правку. Фото уходит в Google или Higgsfield, только когда нажал сам. Нейросеть ставит невидимую метку ИИ.', 1),
  ('Дорисовать края', 'Google Photos, Apple «Фото»: Extend', 'Горизонтальное фото превращается в вертикальное для сторис: нейросеть дорисовывает небо, стену, стол.', 'Тоже несколько центов. Дорисованное — выдумка, для документальных кадров не годится.', 0),
  ('Закрасить личное', 'Google Photos: Redact', 'Перед публикацией приложение само находит на скриншоте текст и лица, ты нажимаешь, что скрыть.', 'Бесплатно, на айфоне.', 0),
  ('Размыть или убрать фон', 'Google Photos, Apple «Фото»', 'Айфон сам выделяет человека или предмет. Дальше размытие, ровный цвет или вырезка для карусели.', 'Бесплатно, на айфоне.', 0),
 ]),
 ('Видео', 'Простое делает айфон, необычное — Higgsfield.', [
  ('Обрезать и склеить', 'Google Photos, Apple «Фото»', 'Начало и конец, скорость, звук, 9:16, склейка нескольких роликов.', 'Бесплатно, на айфоне.', 1),
  ('Лучшие моменты дня', 'Google Photos: Highlight video', 'Выбрал день или серию, приложение находит живые моменты и собирает ролик на 15–30 секунд. Ты меняешь порядок и отправляешь.', 'Бесплатно: в iOS 27 появился разбор видео для приложений. На твоих роликах ещё не пробовал, начну с пробы.', 1),
  ('Субтитры', 'CapCut', 'Наша расшифровка на сервере уже есть. Слова ложатся на видео, ты правишь ошибки.', 'Бесплатно.', 0),
  ('Оживить фото', 'Google Photos: Photo to video', 'Из фото получается ролик на несколько секунд.', 'Higgsfield, 5–7,5 кредита, примерно 25–37 центов. Лицо может поплыть, поэтому лучше для природы и предметов.', 0),
  ('Правка видео словами', 'Google Photos: Video Remix', 'Убрать предмет, сменить фон или стиль в коротком ролике.', 'Higgsfield, около 7,5 кредита за ролик. Ждать минуты, удачно выходит не всегда.', 0),
 ]),
 ('Найти и разобрать', 'То, ради чего открывают архив.', [
  ('Лучший кадр из похожих', 'Google Photos: стопки', 'Похожие снимки складываются в стопку, сверху лучший: глаза открыты, резко. Ничего не удаляется.', 'Бесплатно.', 1),
  ('Поиск словами по-русски', 'Google Photos, Apple «Фото»', '«Чайник на подоконнике», «Ира в горах», «чек из Interspar». Уже в плане.', 'Бесплатно, на нашем сервере.', 1),
  ('Спросить у архива', 'Google Photos: Ask Photos', '«Когда мы последний раз были в Киеве и с кем?» Отвечает Claude по фото и дневнику Life. У Google твоего дневника нет.', 'Идёт из твоей подписки Claude.', 0),
  ('В этот день', 'Google Photos, Apple «Фото»', 'Утром сверху ленты: что было год, два и пять лет назад, с твоими словами из дневника. Готовый повод для сторис.', 'Бесплатно.', 0),
  ('Текст с фото', 'Google Lens, Apple «Фото»', 'Нажал на текст в кадре — скопировал или перевёл. Удобно для немецких писем.', 'Бесплатно, на айфоне.', 0),
 ]),
]
h, n = [], 0
for name, sub, items in G:
    h.append(f'<h2>{e(name)}</h2><p>{e(sub)}</p>')
    for t, who, how, cost, rec in items:
        n += 1
        h.append(f'<section class="sit" data-id="{n}"><h3><i>{n}</i>{e(t)}{"<span class=rec>Советую</span>" if rec else ""}<em></em></h3><div class="vars f3"><div class="v now what"><span class="tag">Есть в: {e(who)}</span>{e(how)}<small>{e(cost)}</small></div>'
                 f'<button class="v" data-v="Делаем" aria-pressed="false"><span class="tag">Делаем</span>В ближайшие билды</button><button class="v" data-v="Потом" aria-pressed="false"><span class="tag">Потом</span>Хорошо бы, но не сейчас</button></div>'
                 f'<textarea class="nt" rows="1" placeholder="Твои слова, если есть"></textarea></section>')
CSS = '''.vars.f3{grid-template-columns:minmax(0,2.4fr) minmax(0,1fr) minmax(0,1fr)!important}.what small{display:block;margin-top:10px;font-size:14px;line-height:1.45;opacity:.72}.rec{margin-left:10px;font-size:13px;font-weight:500;color:var(--ok);border:1px solid var(--ok);border-radius:99px;padding:2px 10px;vertical-align:middle;white-space:nowrap}
.no{background:#fff;border-radius:16px;padding:6px 22px;margin-top:14px}.no div{padding:14px 0;border-bottom:1px solid #e6e6e2;line-height:1.5}.no div:last-child{border:0}.no b{display:block}
@media(max-width:760px){.vars.f3{grid-template-columns:1fr 1fr!important}.what{grid-column:1/-1}}'''
page = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow"><title>Что добавить в Images</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@300..800&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="desk.css"><style>{CSS}</style></head><body>
<div class="lay"><main id="app" data-name="Images: что добавить" data-frames="" data-key="images-features-2">
<p class="kick">Images · 23 декабря 2026</p><h1>Что добавить в Images</h1>
<p class="lede">Лучшее из Google Photos и «Фото» Apple, {n} функций. Нажми «Делаем» или «Потом», ненужное пропусти. Ответ сохраняется сам, потом напиши в чат «готово».</p>
{"".join(h)}
<h2>Чего внутри Images не будет</h2><p>И как это обойти.</p>
<div class="no">
<div><b>Инструменты Apple: Clean Up, Extend, Reframe</b>Другим приложениям Apple их не даёт. Обход работает уже сейчас и бесплатно: поправь снимок в «Фото», Images сам заберёт и готовый вид, и исходник (с билда 0.10).</div>
<div><b>Функции самого Google Photos</b>К себе их не подключить, а часть новинок пока только в США или на Android. Но правка у Google работает на Nano Banana, её мы можем взять напрямую — пункт 3.</div>
<div><b>Best Take: собрать удачные лица с нескольких кадров</b>Есть только на телефонах Pixel. Вместо него — выбор лучшего кадра, пункт 12. Лица подменять не советую.</div>
</div>
<p class="foot">Цены Higgsfield проверены 23 декабря, правка видео — 25 ноября. Кредит посчитан как 59 € за 1 200 кредитов.</p>
</main><aside class="ans" id="ans"></aside></div><script src="desk.js"></script></body></html>'''
Path(__file__).with_name('site').joinpath('index.html').write_text(page)
print(n, 'функций')
