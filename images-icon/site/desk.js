/* «Стол»: согласование по разметке, данных в скрипте нет.
   <main id="app" data-name="Норбу" data-frames="Раскадровка «…»" data-key="norbu-casting">
     <section class="sit" data-id="1"> … <button class="v" data-v="A">…</button> … <textarea class="nt"></textarea></section>
     <div class="f" data-id="0:19"> … <div class="tg"><button class="ok">Ок</button><button class="fx">Править</button></div><textarea class="nt"></textarea></div>
   <aside class="ans" id="ans"></aside>  — панель ответа рисуется сама.
   Выбор хранится в браузере (localStorage, ключ data-key) и с 09.12.2026 сам сохраняется на сервере
   (PageAnswers, см. ../answers.js): Claude читает его командой ~/.claude/scripts/pages/answers.sh <имя>.
   Кнопка «Скопировать ответ» осталась запасным путём. */
/* --- PageAnswers: копия ../answers.js, чтобы страница не зависела от второго файла --- */
(function () {
  if (window.PageAnswers) return;
  const seg = location.pathname.split('/').filter(Boolean)[0] || '';
  const ok = /(^|\.)site\.maxdzhabali\.com$/.test(location.hostname) && !!seg;
  const url = '/_answers/' + seg, cbs = [];
  let timer = null, last = '';
  const say = (s, at) => cbs.forEach(f => { try { f(s, at); } catch (e) {} });
  const hhmm = iso => { const d = iso ? new Date(iso) : new Date(); return isNaN(d) ? '' : d.toLocaleTimeString('ru-RU', { hour: '2-digit', minute: '2-digit' }); };
  window.PageAnswers = {
    enabled: ok, time: hhmm,
    load() { return ok ? fetch(url, { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(j => j && j.saved_at ? j : null).catch(() => null) : Promise.resolve(null); },
    save(data, text) {
      if (!ok) return; const body = JSON.stringify({ data, text }); if (body === last) return;
      clearTimeout(timer); say('saving');
      timer = setTimeout(() => fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body, keepalive: true })
        .then(r => r.ok ? r.json() : Promise.reject()).then(j => { last = body; say('saved', hhmm(j.saved_at)); }).catch(() => say('error')), 700);
    },
    onStatus(f) { cbs.push(f); }
  };
})();
(function () {
  const app = document.getElementById('app'), ans = document.getElementById('ans');
  if (!app || !ans) return;
  const KEY = 'review:' + (app.dataset.key || location.pathname);
  const sits = [...app.querySelectorAll('.sit')], frames = [...app.querySelectorAll('.f')];
  const sid = (el, i) => el.dataset.id || String(i + 1);
  let S = { pick: {}, note: {}, flag: {}, fnote: {} };
  try { const x = JSON.parse(localStorage.getItem(KEY) || 'null'); if (x && x.pick) S = Object.assign(S, x); } catch (e) {}
  const keep = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
  const save = () => { S.at = Date.now(); keep(); paint(); if (window.PageAnswers) PageAnswers.save(S, answer()); };
  const grow = t => { t.style.height = 'auto'; t.style.height = t.scrollHeight + 'px'; };
  function answer() {
    const a = [];
    if (sits.length) a.push((app.dataset.name ? app.dataset.name + ': ' : '') + sits.map((s, i) => sid(s, i) + (S.pick[sid(s, i)] || '–')).join(', '));
    const n = sits.map((s, i) => S.note[sid(s, i)] ? `${sid(s, i)} — «${S.note[sid(s, i)].trim()}»` : '').filter(Boolean);
    if (n.length) a.push('Правки: ' + n.join('; '));
    if (frames.length) {
      const f = frames.map((x, j) => S.flag[sid(x, j)] ? sid(x, j) + (S.fnote[sid(x, j)] ? ` — «${S.fnote[sid(x, j)].trim()}»` : '') : '').filter(Boolean);
      a.push((app.dataset.frames || 'Кадры') + ': ' + (f.length ? 'править ' + f.join('; ') : 'всё ок'));
    }
    return a.join('\n');
  }
  ans.innerHTML = `<h4>Ответ</h4><p class="pr"></p>` + (sits.length ? `<div class="bar"><i></i></div><div class="slots">${sits.map((s, i) => { if (!s.id) s.id = 'sit-' + sid(s, i); return `<a href="#${s.id}"></a>`; }).join('')}</div>` : '') + `<pre></pre><button class="go">Скопировать ответ</button><button class="rs">Сбросить</button>`;
  const fill = () => {
    sits.forEach((s, i) => { const t = s.querySelector('.nt'); if (t) t.value = S.note[sid(s, i)] || ''; });
    frames.forEach((f, j) => { const t = f.querySelector('.nt'); if (t) t.value = S.fnote[sid(f, j)] || ''; });
  };
  fill();
  const sv = document.createElement('p'); sv.className = 'sv'; ans.appendChild(sv);
  if (window.PageAnswers && PageAnswers.enabled) {
    sv.textContent = 'Ответ сохраняется сам. Копировать не нужно.';
    PageAnswers.onStatus((s, at) => { sv.textContent = s === 'saved' ? `Сохранено в ${at}. Напиши Claude «готово» — он прочитает сам.` : s === 'saving' ? 'Сохраняю…' : 'Не сохранилось. Скопируй ответ кнопкой.'; sv.classList.toggle('bad', s === 'error'); });
  }
  function paint() {
    const picked = sits.filter((s, i) => S.pick[sid(s, i)]).length, flagged = frames.filter((f, j) => S.flag[sid(f, j)]).length;
    sits.forEach((s, i) => { const id = sid(s, i);
      s.querySelectorAll('button.v').forEach(b => b.setAttribute('aria-pressed', S.pick[id] === b.dataset.v));
      s.classList.toggle('done', !!S.pick[id]);
      const em = s.querySelector('h3 em'); if (em) em.textContent = S.pick[id] ? `выбран ${id}${S.pick[id]}` : ''; });
    frames.forEach((f, j) => { const on = !!S.flag[sid(f, j)]; f.classList.toggle('fix', on);
      const ok = f.querySelector('.ok'), fx = f.querySelector('.fx'); if (ok) ok.setAttribute('aria-pressed', !on); if (fx) fx.setAttribute('aria-pressed', on); });
    ans.querySelector('.pr').textContent = [sits.length ? `Выбрано ${picked} из ${sits.length}` : '', frames.length ? `на правку ${flagged}` : ''].filter(Boolean).join(' · ');
    if (sits.length) { ans.querySelector('.bar i').style.width = picked / sits.length * 100 + '%';
      ans.querySelectorAll('.slots a').forEach((a, i) => { const id = sid(sits[i], i); a.className = (S.pick[id] ? 'on' : '') + (S.note[id] ? ' nt-on' : ''); a.textContent = id + (S.pick[id] || ''); }); }
    ans.querySelector('pre').textContent = answer();
  }
  function copy(btn) {
    const t = answer(), done = () => { const o = btn.textContent; btn.textContent = 'Скопировано'; setTimeout(() => btn.textContent = o, 1400); };
    const fb = () => { const ta = document.createElement('textarea'); ta.value = t; ta.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); } catch (e) {} ta.remove(); done(); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(t).then(done, fb); else fb();
  }
  document.addEventListener('click', e => {
    const v = e.target.closest('.sit button.v');
    if (v) { const s = v.closest('.sit'), id = sid(s, sits.indexOf(s)); if (S.pick[id] === v.dataset.v) delete S.pick[id]; else S.pick[id] = v.dataset.v; return save(); }
    const t = e.target.closest('.f .tg button');
    if (t) { const f = t.closest('.f'), id = sid(f, frames.indexOf(f)); if (t.classList.contains('fx')) S.flag[id] = 1; else { delete S.flag[id]; } return save(); }
    const go = e.target.closest('.ans .go'); if (go) return copy(go);
    if (e.target.closest('.ans .rs')) { S = { pick: {}, note: {}, flag: {}, fnote: {} }; app.querySelectorAll('.nt').forEach(x => x.value = ''); save(); }
  });
  document.addEventListener('input', e => {
    const n = e.target.closest('.nt'); if (!n) return; grow(n);
    const s = n.closest('.sit'), f = n.closest('.f'), val = n.value.trim();
    if (s) { const id = sid(s, sits.indexOf(s)); if (val) S.note[id] = n.value; else delete S.note[id]; }
    else if (f) { const id = sid(f, frames.indexOf(f)); if (val) { S.fnote[id] = n.value; S.flag[id] = 1; } else delete S.fnote[id]; }
    save();
  });
  if (window.PageAnswers) PageAnswers.load().then(j => {
    if (!j || !j.data || !j.data.pick || (j.data.at || 0) <= (S.at || 0)) return;
    S = Object.assign({ pick: {}, note: {}, flag: {}, fnote: {} }, j.data); keep(); fill(); paint();
    sv.textContent = `Подтянул сохранённое в ${PageAnswers.time(j.saved_at)}.`;
  });
  window.DeskReview = { answer };
  paint();
})();
