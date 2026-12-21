/* MQ Ôn Thi — khung ôn thi đa chứng chỉ, chạy offline (PWA).
   Nội dung nằm trong data/: catalog.json liệt kê kỳ thi → môn → file gói câu hỏi.
   Thêm chứng chỉ mới = thêm 1 mục trong catalog.json + các file môn, không sửa code. */
'use strict';
const APP_VERSION = '1.2.0';
const STORE_KEY = 'mqonthi.v1';
const DAY = 86400000;
const SRS_DAYS = [0, 1, 2, 4, 8, 16, 32];

/* ---------- tiện ích ---------- */
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmtNum = n => Number(n).toLocaleString('vi-VN');
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const pct = (a, b) => b ? Math.round(a * 100 / b) : 0;
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove('show'), 2200); }
function todayKey(d = new Date()) { return d.toISOString().slice(0, 10); }

/* ---------- lưu trữ ---------- */
const defaultState = () => ({ v: 1, examId: null, examDates: {}, dailyGoal: 40, srs: {}, qlog: {}, wrong: {}, exLog: {}, exams: [], days: {}, custom: {} });
let S = defaultState();
function load() { try { const raw = localStorage.getItem(STORE_KEY); if (raw) S = Object.assign(defaultState(), JSON.parse(raw)); } catch (e) { console.warn(e); } }
function save() { try { localStorage.setItem(STORE_KEY, JSON.stringify(S)); } catch (e) { toast('Bộ nhớ đầy, hãy xuất sao lưu'); } }
function bumpToday(n = 1) { const k = todayKey(); S.days[k] = (S.days[k] || 0) + n; }

/* ---------- dữ liệu ---------- */
let CATALOG = null; const PACKS = {};
async function getJSON(url) { const r = await fetch(url, { cache: 'no-cache' }).catch(() => null) || await caches.match(url); if (!r || !r.ok) throw new Error('Không tải được ' + url); return r.json(); }
async function loadCatalog() { CATALOG = await getJSON('data/catalog.json'); if (!S.examId || !CATALOG.exams.find(e => e.id === S.examId)) S.examId = CATALOG.exams[0].id; }
const exam = () => CATALOG.exams.find(e => e.id === S.examId);
const subjectMeta = sid => exam().subjects.find(s => s.id === sid);
async function pack(sid) {
  const key = S.examId + '/' + sid;
  if (!PACKS[key]) {
    const base = await getJSON(subjectMeta(sid).file);
    const extra = (S.custom[key]) || { notes: [], cards: [], questions: [], exercises: [] };
    const merge = k => (base[k] || []).concat((extra[k] || []).map(x => Object.assign({ custom: true }, x)));
    PACKS[key] = { ...base, notes: merge('notes'), cards: merge('cards'), questions: merge('questions'), exercises: merge('exercises') };
  }
  return PACKS[key];
}
const uid = (sid, kind, id) => S.examId + '/' + sid + '/' + kind + '/' + id;
function topicName(p, tid) { const t = (p.topics || []).find(t => t.id === tid); return t ? t.name : 'Tất cả chuyên đề'; }
const byTopic = (arr, tid) => tid && tid !== 'all' ? arr.filter(x => x.topic === tid) : arr;

/* ---------- thống kê ---------- */
function mastery(p, sid, tid) {
  const qs = byTopic(p.questions, tid), cs = byTopic(p.cards, tid);
  let good = 0, tot = qs.length + cs.length;
  qs.forEach(q => { const l = S.qlog[uid(sid, 'q', q.id)]; if (l && l.last) good++; });
  const xs = byTopic(p.exercises, tid); tot += xs.length; xs.forEach(x => { const l = S.exLog[uid(sid, 'x', x.id)]; if (l && l.last === 1) good++; });
  cs.forEach(c => { const s = S.srs[uid(sid, 'c', c.id)]; if (s && s.box >= 3) good++; });
  return pct(good, tot);
}
function dueCards(p, sid, tid) { const now = Date.now(); return byTopic(p.cards, tid).filter(c => { const s = S.srs[uid(sid, 'c', c.id)]; return !s || s.due <= now; }); }
function daysLeft() { const d = S.examDates[S.examId] || exam().examDate; if (!d) return null; return Math.ceil((new Date(d + 'T00:00:00') - new Date(todayKey() + 'T00:00:00')) / DAY); }
function wrongList() { const pre = S.examId + '/'; return Object.keys(S.wrong).filter(k => k.startsWith(pre)); }

/* ---------- router ---------- */
const routes = [];
const route = (re, fn) => routes.push([re, fn]);
let cleanup = null;
async function render() {
  if (cleanup) { cleanup(); cleanup = null; }
  const h = location.hash.slice(1) || '/';
  const tab = h === '/' ? 'home' : h.split('/')[1];
  document.querySelectorAll('.tabbar a').forEach(a => a.classList.toggle('on', a.dataset.tab === tab));
  $('#btnBack').style.visibility = h === '/' ? 'hidden' : 'visible';
  for (const [re, fn] of routes) { const m = h.match(re); if (m) { try { await fn(...m.slice(1).map(decodeURIComponent)); } catch (e) { console.error(e); view(`<div class="card"><b>Có lỗi</b><p class="muted">${esc(e.message)}</p><a class="btn" href="#/">Về trang chủ</a></div>`); } $('#app').focus({ preventScroll: true }); window.scrollTo(0, 0); return; } }
  location.hash = '#/';
}
const view = html => { $('#app').innerHTML = html; };
const setTitle = t => { $('#title').textContent = t; };

/* ---------- trang chủ ---------- */
route(/^\/$/, async () => {
  const ex = exam(); setTitle(ex.short || ex.name);
  const dl = daysLeft(), done = S.days[todayKey()] || 0;
  let subj = '';
  for (const s of ex.subjects) {
    const p = await pack(s.id), m = mastery(p, s.id), due = dueCards(p, s.id).length;
    subj += `<a class="tile" href="#/s/${s.id}"><div class="row"><b>${esc(s.name)}</b><span class="small muted">${m}%</span></div><div class="bar"><i style="width:${m}%"></i></div><small>${p.questions.length} câu · ${p.cards.length} thẻ · ${p.exercises.length} bài tập${due ? ` · <b style="display:inline;color:var(--gold-ink)">${due} thẻ đến hạn</b>` : ''}</small></a>`;
  }
  view(`
  <div class="card hero">
    <div class="small muted">${esc(ex.name)}</div>
    ${dl !== null ? `<div class="big">${dl > 0 ? 'Còn ' + dl + ' ngày' : dl === 0 ? 'Hôm nay thi' : 'Đã qua ngày thi'}</div>` : `<div class="big">Chưa đặt ngày thi</div>`}
    <div class="small">Hôm nay đã làm ${done}/${S.dailyGoal} lượt</div>
    <div class="bar"><i style="width:${Math.min(100, pct(done, S.dailyGoal))}%"></i></div>
  </div>
  <h2>Môn thi</h2><div class="grid">${subj}</div>
  <h2>Ôn nhanh</h2>
  <div class="grid">
    <a class="tile" href="#/wrong"><b>Sổ câu sai</b><small>${wrongList().length} câu cần làm lại</small></a>
    <a class="tile" href="#/stats"><b>Tiến độ</b><small>Theo chuyên đề, lịch sử thi thử</small></a>
  </div>
  ${ex.note ? `<p class="small muted" style="margin-top:16px">${esc(ex.note)}</p>` : ''}`);
});

/* ---------- trang môn ---------- */
route(/^\/s\/([^/]+)$/, async sid => {
  const s = subjectMeta(sid), p = await pack(sid); setTitle(s.name);
  const t = s.exam || {};
  let topics = `<a class="tile" href="#/s/${sid}/all"><div class="row"><b>Tất cả chuyên đề</b><span class="small muted">${mastery(p, sid)}%</span></div></a>`;
  for (const tp of p.topics) {
    const n = byTopic(p.questions, tp.id).length + byTopic(p.cards, tp.id).length + byTopic(p.exercises, tp.id).length;
    if (!n && !byTopic(p.notes, tp.id).length) continue;
    const m = mastery(p, sid, tp.id);
    topics += `<a class="tile" href="#/s/${sid}/${tp.id}"><div class="row"><b>${esc(tp.name)}</b><span class="small muted">${m}%</span></div><div class="bar"><i style="width:${m}%"></i></div></a>`;
  }
  view(`<div class="card"><h1>${esc(s.name)}</h1><p class="muted small">${esc(s.scope || '')}</p>
  <p class="small">Đề thi thử: ${t.minutes || '?'} phút · ${t.mcq?.count || 0} câu trắc nghiệm${t.exercises?.count ? ' + ' + t.exercises.count + ' bài tập' : ''} · đạt từ ${t.pass || 50}/100</p>
  <a class="btn primary block" href="#/exam/${sid}">Thi thử bấm giờ</a></div>
  <h2>Chọn chuyên đề để học</h2><div class="grid">${topics}</div>`);
});

/* ---------- trang chuyên đề: 6 chế độ ---------- */
route(/^\/s\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid); setTitle(topicName(p, tid));
  const c = k => byTopic(p[k], tid).length, due = dueCards(p, sid, tid).length;
  const m = (href, name, desc, n) => `<a class="tile" href="${href}"${n ? '' : ' style="opacity:.5"'}><b>${name}</b><small>${desc}</small></a>`;
  view(`<h1>${esc(topicName(p, tid))}</h1><div class="grid">
   ${m(`#/notes/${sid}/${tid}`, '1. Tóm tắt điều luật', c('notes') + ' mục cần nhớ', c('notes'))}
   ${m(`#/cards/${sid}/${tid}`, '2. Thẻ ghi nhớ', due + ' thẻ đến hạn / ' + c('cards'), c('cards'))}
   ${m(`#/recall/${sid}/${tid}`, '3. Chép lại để nhớ', 'Gõ lại ý chính rồi so bản gốc', c('notes') + c('cards'))}
   ${m(`#/quiz/${sid}/${tid}`, '4. Trắc nghiệm', c('questions') + ' câu, có giải thích', c('questions'))}
   ${m(`#/ex/${sid}/${tid}`, '5. Bài tập tình huống', c('exercises') + ' bài tính toán, định khoản', c('exercises'))}
   ${m(`#/exam/${sid}`, '6. Thi thử', 'Bấm giờ như thi thật', 1)}
  </div>`);
});

/* ---------- 1. tóm tắt ---------- */
route(/^\/notes\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid); setTitle('Tóm tắt');
  const all = byTopic(p.notes, tid), list = all.filter(n => n.pin).concat(all.filter(n => !n.pin)); // bảng ngưỡng hiện trước
  view(`<h1>${esc(topicName(p, tid))}</h1>` + (list.map(n => `<div class="card"><h3>${esc(n.title)}</h3><div class="pre">${esc(n.body)}</div>${n.ref ? `<div class="ref">Căn cứ: ${esc(n.ref)}</div>` : ''}${n.review ? '<div class="ref"><span class="badge">Cần duyệt lại</span></div>' : ''}</div>`).join('') || '<p class="muted">Chưa có nội dung.</p>'));
  bumpToday(0); save();
});

/* ---------- 2. thẻ ghi nhớ (lặp lại ngắt quãng) ---------- */
route(/^\/cards\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid); setTitle('Thẻ ghi nhớ');
  let queue = shuffle(dueCards(p, sid, tid)), idx = 0, flipped = false, done = 0;
  const extraAll = () => { queue = shuffle(byTopic(p.cards, tid)); idx = 0; draw(); };
  function draw() {
    if (idx >= queue.length) { view(`<div class="card center"><h3>Xong lượt ôn</h3><p class="muted">Đã ôn ${done} thẻ. Thẻ tiếp theo sẽ đến hạn theo lịch lặp lại.</p><div class="btn-row"><button class="btn" id="again">Ôn thêm tất cả thẻ</button><a class="btn primary" href="#/s/${sid}/${tid}">Xong</a></div></div>`); $('#again').onclick = extraAll; return; }
    const c = queue[idx], st = S.srs[uid(sid, 'c', c.id)];
    view(`<div class="row small muted"><span>${idx + 1}/${queue.length}</span><span>Hộp ${st ? st.box : 0}/6</span></div>
    <div class="card flash" id="fc">${esc(flipped ? c.back : c.front)}${flipped && c.ref ? `<div class="ref">Căn cứ: ${esc(c.ref)}</div>` : ''}${!flipped ? '<div class="small muted" style="margin-top:10px">Chạm để lật thẻ</div>' : ''}</div>
    ${flipped ? `<div class="btn-row"><button class="btn" data-g="0">Quên</button><button class="btn gold" data-g="1">Nhớ mờ</button><button class="btn primary" data-g="2">Nhớ</button></div>` : `<button class="btn block" id="flip">Lật thẻ</button>`}`);
    const flip = () => { flipped = true; draw(); };
    $('#fc').onclick = () => { if (!flipped) flip(); };
    if ($('#flip')) $('#flip').onclick = flip;
    document.querySelectorAll('[data-g]').forEach(b => b.onclick = () => grade(c, +b.dataset.g));
  }
  function grade(c, g) {
    const k = uid(sid, 'c', c.id), s = S.srs[k] || { box: 0 };
    if (g === 0) { s.box = 0; s.due = Date.now() + 10 * 60000; queue.push(c); }
    else if (g === 1) { s.due = Date.now() + DAY; }
    else { s.box = Math.min(6, s.box + 1); s.due = Date.now() + SRS_DAYS[s.box] * DAY; }
    S.srs[k] = s; done++; bumpToday(); save(); idx++; flipped = false; draw();
  }
  draw();
});

/* ---------- 3. chép lại để nhớ ---------- */
function compareText(src, typed) {
  const norm = s => s.toLowerCase().normalize('NFC').replace(/[^\p{L}\p{N}%\s]/gu, ' ').split(/\s+/).filter(Boolean);
  const a = norm(src), b = new Set(norm(typed));
  const hit = a.filter(w => b.has(w)).length;
  const html = src.split(/(\s+)/).map(tok => { const w = norm(tok)[0]; return !w ? esc(tok) : b.has(w) ? `<ins>${esc(tok)}</ins>` : `<del>${esc(tok)}</del>`; }).join('');
  return { score: pct(hit, a.length), html };
}
route(/^\/recall\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid); setTitle('Chép lại để nhớ');
  const items = shuffle(byTopic(p.notes, tid).map(n => ({ q: n.title, a: n.body, ref: n.ref })).concat(byTopic(p.cards, tid).map(c => ({ q: c.front, a: c.back, ref: c.ref }))));
  let i = 0;
  function draw() {
    if (i >= items.length) { view(`<div class="card center"><h3>Đã chép hết</h3><a class="btn primary" href="#/s/${sid}/${tid}">Xong</a></div>`); return; }
    const it = items[i];
    view(`<div class="small muted">${i + 1}/${items.length}</div><div class="card"><h3>${esc(it.q)}</h3><label for="ta">Gõ lại nội dung theo trí nhớ</label><textarea id="ta" placeholder="Viết lại ý chính, con số, căn cứ…"></textarea><div class="err" id="er"></div><div class="btn-row"><button class="btn" id="skip">Xem bản gốc</button><button class="btn primary" id="chk">So với bản gốc</button></div></div><div id="res"></div>`);
    const show = typed => {
      const r = compareText(it.a, typed);
      $('#res').innerHTML = `<div class="card"><div class="row"><b>Bản gốc</b>${typed ? `<span class="badge ${r.score >= 70 ? 'green' : ''}">Khớp ${r.score}%</span>` : ''}</div><div class="pre diff">${typed ? r.html : esc(it.a)}</div>${it.ref ? `<div class="ref">Căn cứ: ${esc(it.ref)}</div>` : ''}<p class="small muted">Chữ nền xanh là ý anh đã chép đúng, nền đỏ là ý còn thiếu.</p><div class="btn-row"><button class="btn" id="redo">Chép lại câu này</button><button class="btn primary" id="next">Câu tiếp</button></div></div>`;
      $('#redo').onclick = draw; $('#next').onclick = () => { i++; draw(); };
      bumpToday(); save();
    };
    $('#ta').oninput = () => { $('#er').textContent = ''; };
    $('#chk').onclick = () => { const v = $('#ta').value.trim(); if (!v) { $('#er').textContent = 'Hãy gõ nội dung trước khi so'; return; } show(v); };
    $('#skip').onclick = () => show('');
  }
  draw();
});

/* ---------- 4. trắc nghiệm ---------- */
function recordQ(sid, q, ok) {
  const k = uid(sid, 'q', q.id), l = S.qlog[k] || { n: 0, ok: 0 };
  l.n++; if (ok) l.ok++; l.last = ok; S.qlog[k] = l;
  if (ok) delete S.wrong[k]; else S.wrong[k] = Date.now();
  bumpToday();
}
function qCard(q, chosen, reveal, num) {
  const opts = q.options.map((o, i) => { let cls = 'opt'; if (reveal) { if (i === q.answer) cls += ' right'; else if (i === chosen) cls += ' wrong'; } else if (i === chosen) cls += ' sel'; return `<button class="${cls}" data-i="${i}">${'ABCDEFG'[i]}. ${esc(o)}</button>`; }).join('');
  return `<div class="card">${num ? `<div class="small muted">${num}</div>` : ''}<div class="pre"><b>${esc(q.q)}</b></div>${q.review ? '<span class="badge">Cần duyệt lại</span>' : ''}${opts}${reveal ? `<div class="explain">${esc(q.explain || '')}${q.ref ? `<div class="ref">Căn cứ: ${esc(q.ref)}</div>` : ''}</div>` : ''}</div>`;
}
async function runQuiz(sid, list, title, back) {
  setTitle(title);
  let i = 0, right = 0; list = shuffle(list);
  function draw(chosen = null) {
    if (i >= list.length) { view(`<div class="card center"><h3>Kết quả: ${right}/${list.length} câu đúng (${pct(right, list.length)}%)</h3><div class="btn-row"><a class="btn" href="#/wrong">Xem sổ câu sai</a><a class="btn primary" href="${back}">Xong</a></div></div>`); return; }
    const q = list[i], reveal = chosen !== null;
    view(qCard(q, chosen, reveal, `Câu ${i + 1}/${list.length}`) + (reveal ? `<button class="btn primary block" id="next">Câu tiếp</button>` : ''));
    if (!reveal) document.querySelectorAll('.opt').forEach(b => b.onclick = () => { const c = +b.dataset.i, ok = c === q.answer; if (ok) right++; recordQ(sid, q, ok); save(); draw(c); });
    else $('#next').onclick = () => { i++; draw(); };
  }
  draw();
}
route(/^\/quiz\/([^/]+)\/([^/]+)$/, async (sid, tid) => { const p = await pack(sid); const l = byTopic(p.questions, tid); if (!l.length) { view('<p class="muted">Chưa có câu hỏi.</p>'); return; } runQuiz(sid, l, 'Trắc nghiệm', `#/s/${sid}/${tid}`); });

/* ---------- 5. bài tập tình huống ---------- */
function exCard(ex, vals, reveal) {
  const steps = ex.steps.map((s, i) => {
    let mark = '';
    if (reveal) { const ok = checkStep(s, vals[i]); mark = ok ? `<span class="badge green">Đúng</span>` : `<span class="badge">Đáp án: ${fmtNum(s.answer)}</span>`; }
    const ph = s.unit === 'TK' ? 'Số hiệu tài khoản, ví dụ 152' : s.unit === '%' ? 'Số %, ví dụ 17' : 'Nhập số, ví dụ 1.250.000';
    return `<label for="st${i}">${esc(s.label)} ${s.unit ? '(' + esc(s.unit) + ')' : ''}</label><div class="row" style="gap:6px"><input id="st${i}" inputmode="decimal" value="${esc(vals[i] ?? '')}" ${reveal ? 'disabled' : ''} placeholder="${ph}">${reveal || s.unit === 'TK' ? '' : `<button class="btn pm" data-pm="${i}" type="button" aria-label="Đổi dấu âm dương" style="min-width:44px;padding:8px">±</button>`}</div>${mark}`;
  }).join('');
  return `<div class="card"><h3>${esc(ex.title)}</h3><div class="pre">${esc(ex.prompt)}</div>${ex.review ? '<span class="badge">Cần duyệt lại</span>' : ''}${steps}${reveal ? `<div class="explain pre">${esc(ex.solution || '')}${ex.ref ? `<div class="ref">Căn cứ: ${esc(ex.ref)}</div>` : ''}</div>` : ''}</div>`;
}
const parseNum = v => { if (v == null) return NaN; const s = String(v).trim().replace(/\s/g, ''); if (!s) return NaN; const t = /,\d{1,2}$/.test(s) ? s.replace(/\./g, '').replace(',', '.') : s.replace(/[.,](?=\d{3}(\D|$))/g, '').replace(',', '.'); return Number(t); };
const checkStep = (s, v) => { const n = parseNum(v); return !isNaN(n) && Math.abs(n - s.answer) <= (s.tol ?? Math.max(1, Math.abs(s.answer) * 0.001)); };
function scoreEx(ex, vals) { const ok = ex.steps.filter((s, i) => checkStep(s, vals[i])).length; return ok / ex.steps.length; }
function bindPM() { document.querySelectorAll('[data-pm]').forEach(b => b.onclick = () => { const el = $('#st' + b.dataset.pm); const v = el.value.trim(); el.value = v.startsWith('-') ? v.slice(1) : '-' + v; }); }
const EX_BATCH = 10;
route(/^\/ex\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid); setTitle('Bài tập');
  const all = byTopic(p.exercises, tid);
  if (!all.length) { view('<p class="muted">Chưa có bài tập cho chuyên đề này.</p>'); return; }
  const fresh = all.filter(e => !S.exLog[uid(sid, 'x', e.id)]), weak = all.filter(e => { const l = S.exLog[uid(sid, 'x', e.id)]; return l && l.last < 1; });
  let list = [], i = 0, score = 0;
  const newBatch = () => { const f = all.filter(e => !S.exLog[uid(sid, 'x', e.id)]); const w = all.filter(e => { const l = S.exLog[uid(sid, 'x', e.id)]; return l && l.last < 1; }); list = shuffle(w).slice(0, 3).concat(shuffle(f)).slice(0, EX_BATCH); if (list.length < EX_BATCH) list = list.concat(shuffle(all.filter(e => !list.includes(e)))).slice(0, EX_BATCH); i = 0; score = 0; };
  function intro() {
    view(`<div class="card"><h3>${esc(topicName(p, tid))}</h3><p>${all.length} bài · đã làm ${all.length - fresh.length} · chưa đúng hết ${weak.length}</p><p class="small muted">Mỗi lượt ${EX_BATCH} bài ngẫu nhiên, ưu tiên bài chưa làm và bài làm sai. Số âm bấm nút ±.</p><button class="btn primary block" id="go">Bắt đầu lượt ${EX_BATCH} bài</button></div>`);
    $('#go').onclick = () => { newBatch(); draw(); };
  }
  function draw(vals = [], reveal = false) {
    if (i >= list.length) { view(`<div class="card center"><h3>Xong lượt: ${score}/${list.length} bài đúng hoàn toàn</h3><div class="btn-row"><button class="btn primary" id="more">Làm tiếp ${EX_BATCH} bài</button><a class="btn" href="#/s/${sid}/${tid}">Xong</a></div></div>`); $('#more').onclick = () => { newBatch(); draw(); }; return; }
    const ex = list[i];
    view(`<div class="small muted">Bài ${i + 1}/${list.length}</div>` + exCard(ex, vals, reveal) + `<div class="err" id="er"></div>` + (reveal ? `<div class="btn-row"><button class="btn" id="redo">Làm lại</button><button class="btn primary" id="next">Bài tiếp</button></div>` : `<button class="btn primary block" id="chk">Chấm bài</button>`));
    if (!reveal) { bindPM(); $('#chk').onclick = () => {
      const v = ex.steps.map((_, k) => $('#st' + k).value);
      if (v.some(x => !String(x).trim())) { $('#er').textContent = 'Hãy điền đủ các ô trước khi chấm'; return; }
      const sc = scoreEx(ex, v), k = uid(sid, 'x', ex.id); { const p = S.exLog[k] || {}; S.exLog[k] = { best: Math.max(sc, p.best || 0), last: sc, n: (p.n || 0) + 1, ok: (p.ok || 0) + (sc === 1 ? 1 : 0) }; } if (sc === 1) score++; bumpToday(); save(); draw(v, true);
    }; }
    else { $('#redo').onclick = () => draw(); $('#next').onclick = () => { i++; draw(); }; }
  }
  intro();
});

/* ---------- 6. thi thử ---------- */
function pickWeighted(list, n, weights) {
  if (!weights) return shuffle(list).slice(0, n);
  const out = [], groups = {}; list.forEach(q => (groups[q.topic] = groups[q.topic] || []).push(q));
  const tot = Object.keys(groups).reduce((a, t) => a + (weights[t] || 1), 0);
  Object.keys(groups).forEach(t => out.push(...shuffle(groups[t]).slice(0, Math.round(n * (weights[t] || 1) / tot))));
  const rest = shuffle(list.filter(q => !out.includes(q)));
  while (out.length < n && rest.length) out.push(rest.pop());
  return shuffle(out).slice(0, n);
}
route(/^\/exam\/([^/]+)$/, async sid => {
  const s = subjectMeta(sid), p = await pack(sid), cfg = s.exam || {}; setTitle('Thi thử');
  const mcqN = Math.min(cfg.mcq?.count || 30, p.questions.length), exN = Math.min(cfg.exercises?.count || 0, p.exercises.length);
  const ptsMcq = cfg.mcq?.points ?? (exN ? 30 : 100), ptsEx = cfg.exercises?.points ?? (100 - ptsMcq);
  view(`<div class="card"><h1>Thi thử: ${esc(s.name)}</h1><p>${mcqN} câu trắc nghiệm (${ptsMcq} điểm)${exN ? ` + ${exN} bài tập (${ptsEx} điểm)` : ''}</p><p>Thời gian ${cfg.minutes || 150} phút · Đạt từ ${cfg.pass || 50}/100</p>${mcqN < (cfg.mcq?.count || 0) ? `<p class="small muted">Ngân hàng hiện có ${p.questions.length} câu nên đề tạm rút gọn; số câu sẽ đủ khi bổ sung thêm nội dung.</p>` : ''}<label for="mins">Thời gian làm bài (phút)</label><input id="mins" type="number" min="5" max="240" value="${cfg.minutes || 150}"><div class="err" id="er"></div><button class="btn primary block" style="margin-top:12px" id="go">Bắt đầu</button></div>`);
  $('#mins').oninput = () => { $('#er').textContent = ''; };
  $('#go').onclick = () => { const m = +$('#mins').value; if (!(m >= 5 && m <= 240)) { $('#er').textContent = 'Nhập số phút từ 5 đến 240'; return; } startExam(sid, s, pickWeighted(p.questions, mcqN, cfg.weights), shuffle(p.exercises).slice(0, exN), m, ptsMcq, ptsEx, cfg.pass || 50); };
});
function startExam(sid, s, qs, exs, minutes, ptsMcq, ptsEx, pass) {
  const items = qs.map(q => ({ t: 'q', q, a: null, flag: false })).concat(exs.map(e => ({ t: 'x', e, v: [], flag: false })));
  let cur = 0; const end = Date.now() + minutes * 60000; let timer;
  const left = () => Math.max(0, end - Date.now());
  const fmt = ms => { const t = Math.ceil(ms / 1000); return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
  function saveInputs() { const it = items[cur]; if (it.t === 'x') it.v = it.e.steps.map((_, k) => ($('#st' + k) || {}).value || ''); }
  function draw() {
    const it = items[cur];
    const nav = items.map((x, k) => `<button data-k="${k}" class="${(x.t === 'q' ? x.a !== null : x.v.some(Boolean)) ? 'done' : ''} ${x.flag ? 'flag' : ''} ${k === cur ? 'cur' : ''}">${x.t === 'q' ? k + 1 : 'BT' + (k - qs.length + 1)}</button>`).join('');
    view(`<div class="row"><b>${esc(s.name)}</b><span class="timer" id="tm">${fmt(left())}</span></div><div class="qnav">${nav}</div>` +
      (it.t === 'q' ? qCard(it.q, it.a, false, `Câu ${cur + 1}/${qs.length}`) : exCard(it.e, it.v, false)) +
      `<div class="btn-row"><button class="btn" id="prev">Câu trước</button><button class="btn gold" id="flag">${it.flag ? 'Bỏ đánh dấu' : 'Đánh dấu xem lại'}</button><button class="btn" id="nxt">Câu sau</button></div><button class="btn primary block" style="margin-top:10px" id="submit">Nộp bài</button>`);
    if (it.t === 'q') document.querySelectorAll('.opt').forEach(b => b.onclick = () => { it.a = +b.dataset.i; draw(); }); else bindPM();
    document.querySelectorAll('.qnav button').forEach(b => b.onclick = () => { saveInputs(); cur = +b.dataset.k; draw(); });
    $('#prev').onclick = () => { saveInputs(); if (cur > 0) cur--; draw(); };
    $('#nxt').onclick = () => { saveInputs(); if (cur < items.length - 1) cur++; draw(); };
    $('#flag').onclick = () => { saveInputs(); it.flag = !it.flag; draw(); };
    $('#submit').onclick = () => { saveInputs(); const blank = items.filter(x => x.t === 'q' ? x.a === null : !x.v.some(Boolean)).length; if (blank && !confirm(`Còn ${blank} câu chưa làm. Vẫn nộp bài?`)) return; finish(); };
  }
  function finish() {
    clearInterval(timer); cleanup = null;
    let ok = 0; qs.forEach((q, k) => { const r = items[k].a === q.answer; if (r) ok++; recordQ(sid, q, r); });
    let exScore = 0; exs.forEach((e, k) => { const sc = scoreEx(e, items[qs.length + k].v); exScore += sc; const key = uid(sid, 'x', e.id); { const p = S.exLog[key] || {}; S.exLog[key] = { best: Math.max(sc, p.best || 0), last: sc, n: (p.n || 0) + 1, ok: (p.ok || 0) + (sc === 1 ? 1 : 0) }; } });
    const total = Math.round((qs.length ? ok / qs.length * ptsMcq : 0) + (exs.length ? exScore / exs.length * ptsEx : 0) + (!qs.length ? ptsMcq : 0) * 0);
    S.exams.push({ exam: S.examId, sid, at: Date.now(), score: total, mcq: ok + '/' + qs.length, minutes }); save();
    const review = items.map((x, k) => x.t === 'q' ? qCard(x.q, x.a, true, `Câu ${k + 1}`) : exCard(x.e, x.v, true)).join('');
    view(`<div class="card hero center"><div class="big">${total}/100</div><b>${total >= pass ? 'Đạt' : 'Chưa đạt'}</b> (mức đạt ${pass})<p class="small">Trắc nghiệm đúng ${ok}/${qs.length}${exs.length ? ` · Bài tập ${Math.round(exScore / exs.length * 100)}%` : ''}</p><a class="btn primary" href="#/s/${sid}">Về môn học</a></div><h2>Xem lại bài làm</h2>${review}`);
  }
  timer = setInterval(() => { const tm = $('#tm'); if (tm) tm.textContent = fmt(left()); if (!left()) { toast('Hết giờ, bài đã được nộp'); saveInputs(); finish(); } }, 1000);
  cleanup = () => clearInterval(timer);
  draw();
}

/* ---------- sổ câu sai ---------- */
route(/^\/wrong$/, async () => {
  setTitle('Sổ câu sai');
  const keys = wrongList(), list = [];
  for (const s of exam().subjects) { const p = await pack(s.id); p.questions.forEach(q => { if (keys.includes(uid(s.id, 'q', q.id))) list.push({ sid: s.id, q }); }); }
  if (!list.length) { view('<div class="card center"><h3>Không còn câu sai</h3><p class="muted">Câu làm sai sẽ tự vào đây. Làm đúng lại thì câu tự rời sổ.</p></div>'); return; }
  view(`<div class="card"><p>${list.length} câu đang trong sổ.</p><button class="btn primary block" id="go">Làm lại tất cả</button></div>` + list.map(x => `<div class="card small"><b>${esc(subjectMeta(x.sid).name)}</b> · ${esc(x.q.q)}</div>`).join(''));
  $('#go').onclick = () => {
    const groups = {}; list.forEach(x => (groups[x.sid] = groups[x.sid] || []).push(x.q));
    const sid = Object.keys(groups)[0]; runQuiz(sid, groups[sid], 'Làm lại câu sai', '#/wrong');
  };
});

/* ---------- tiến độ ---------- */
route(/^\/stats$/, async () => {
  setTitle('Tiến độ'); let html = '';
  for (const s of exam().subjects) {
    const p = await pack(s.id);
    html += `<div class="card"><h3>${esc(s.name)}</h3>` + p.topics.map(t => { const m = mastery(p, s.id, t.id); return `<div class="row small"><span>${esc(t.name)}</span><span>${m}%</span></div><div class="bar"><i style="width:${m}%"></i></div>`; }).join('') + '</div>';
  }
  const ex = S.exams.filter(e => e.exam === S.examId).slice(-15).reverse();
  const last14 = [...Array(14)].map((_, k) => { const d = new Date(Date.now() - (13 - k) * DAY); return { d: d.getDate() + '/' + (d.getMonth() + 1), n: S.days[todayKey(d)] || 0 }; });
  view(`<h1>Tiến độ</h1>${html}
  <div class="card"><h3>14 ngày gần đây</h3><table><tr>${last14.map(x => `<td class="small center">${x.n}<br><span class="muted">${x.d}</span></td>`).join('')}</tr></table></div>
  <div class="card"><h3>Lịch sử thi thử</h3>${ex.length ? `<table><tr><th>Ngày</th><th>Môn</th><th>Điểm</th><th>TN</th></tr>${ex.map(e => `<tr><td>${new Date(e.at).toLocaleDateString('vi-VN')}</td><td>${esc((subjectMeta(e.sid) || {}).name || e.sid)}</td><td>${e.score}</td><td>${e.mcq}</td></tr>`).join('')}</table>` : '<p class="muted small">Chưa có lần thi thử nào.</p>'}</div>`);
});

/* ---------- cài đặt, nhập/xuất ---------- */
const CSV_HEAD = 'mon,chuyen_de,loai,cau_hoi,A,B,C,D,dap_an,giai_thich,can_cu';
function parseCSV(text) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < text.length; i++) { const ch = text[i];
    if (q) { if (ch === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += ch; }
    else if (ch === '"') q = true; else if (ch === ',' || ch === ';' || ch === '\t') { row.push(f); f = ''; }
    else if (ch === '\n') { row.push(f); rows.push(row); row = []; f = ''; } else if (ch !== '\r') f += ch; }
  if (f || row.length) { row.push(f); rows.push(row); }
  return rows.filter(r => r.some(c => c.trim()));
}
function importRows(rows) {
  const head = rows[0].map(h => h.trim().toLowerCase()); const ix = k => head.indexOf(k); let n = 0;
  if (ix('cau_hoi') < 0) throw new Error('File thiếu cột cau_hoi. Dùng file mẫu.');
  rows.slice(1).forEach((r, k) => {
    const sid = (r[ix('mon')] || '').trim(); if (!exam().subjects.find(s => s.id === sid)) return;
    const key = S.examId + '/' + sid; const box = S.custom[key] = S.custom[key] || { notes: [], cards: [], questions: [], exercises: [] };
    const type = (r[ix('loai')] || 'tn').trim().toLowerCase(), topic = (r[ix('chuyen_de')] || '').trim(), id = 'u' + Date.now().toString(36) + k;
    if (type === 'the') box.cards.push({ id, topic, front: r[ix('cau_hoi')], back: r[ix('giai_thich')], ref: r[ix('can_cu')] });
    else { const opts = ['a', 'b', 'c', 'd'].map(c => r[ix(c)]).filter(x => x && x.trim()); const ans = 'ABCD'.indexOf((r[ix('dap_an')] || '').trim().toUpperCase()); if (opts.length < 2 || ans < 0) return; box.questions.push({ id, topic, q: r[ix('cau_hoi')], options: opts, answer: ans, explain: r[ix('giai_thich')], ref: r[ix('can_cu')] }); }
    n++;
  });
  return n;
}
function download(name, text, type) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000); }
route(/^\/settings$/, async () => {
  setTitle('Cài đặt'); const ex = exam();
  const topicsHelp = [];
  for (const s of ex.subjects) { const p = await pack(s.id); topicsHelp.push(`<b>${esc(s.id)}</b> (${esc(s.name)}): ${p.topics.map(t => esc(t.id)).join(', ')}`); }
  view(`<h1>Cài đặt</h1>
  <div class="card"><label for="ex">Kỳ thi đang ôn</label><select id="ex">${CATALOG.exams.map(e => `<option value="${esc(e.id)}" ${e.id === S.examId ? 'selected' : ''}>${esc(e.name)}${e.status ? ' (' + esc(e.status) + ')' : ''}</option>`).join('')}</select>
  <label for="dt">Ngày thi dự kiến</label><input id="dt" type="date" value="${esc(S.examDates[S.examId] || ex.examDate || '')}">
  <label for="goal">Mục tiêu mỗi ngày (lượt thẻ/câu)</label><input id="goal" type="number" min="5" max="500" value="${S.dailyGoal}"><div class="err" id="er"></div>
  <button class="btn primary block" style="margin-top:12px" id="sv">Lưu</button></div>
  <div class="card"><h3>Sao lưu và chuyển máy</h3><p class="small muted">Tiến độ lưu riêng trên từng máy. Xuất file trên máy này rồi nhập ở máy kia (gửi qua Zalo, AirDrop).</p>
  <div class="btn-row"><button class="btn" id="exp">Xuất sao lưu</button><label class="btn" style="margin:0;color:var(--ink)">Nhập sao lưu<input type="file" id="imp" accept=".json,application/json" hidden></label></div></div>
  <div class="card"><h3>Thêm câu hỏi hàng loạt</h3><p class="small muted">Tải file mẫu, mở bằng Excel, điền rồi lưu dạng CSV UTF-8 và nhập lại. Cột loai: tn = trắc nghiệm, the = thẻ ghi nhớ. Cột dap_an: A/B/C/D.</p><p class="small">${topicsHelp.join('<br>')}</p>
  <div class="btn-row"><button class="btn" id="tpl">Tải file mẫu</button><label class="btn" style="margin:0;color:var(--ink)">Nhập file CSV<input type="file" id="csv" accept=".csv,text/csv" hidden></label></div></div>
  <div class="card small muted">Phiên bản ${APP_VERSION} · Nội dung: ${esc(CATALOG.updated || '')}<br>Dữ liệu chỉ lưu trên máy này, không gửi đi đâu.<div class="btn-row"><button class="btn" id="upd">Kiểm tra cập nhật nội dung</button><button class="btn" id="rst">Xóa tiến độ kỳ thi này</button></div></div>`);
  $('#goal').oninput = () => { $('#er').textContent = ''; };
  $('#sv').onclick = () => { const g = +$('#goal').value; if (!(g >= 5 && g <= 500)) { $('#er').textContent = 'Mục tiêu từ 5 đến 500'; return; } S.examId = $('#ex').value; if ($('#dt').value) S.examDates[S.examId] = $('#dt').value; S.dailyGoal = g; save(); toast('Đã lưu'); render(); };
  $('#exp').onclick = () => download(`MQ-OnThi-saoluu-${todayKey()}.json`, JSON.stringify({ app: 'mqonthi', at: Date.now(), state: S }), 'application/json');
  $('#imp').onchange = async e => { try { const d = JSON.parse(await e.target.files[0].text()); if (d.app !== 'mqonthi') throw 0; if (!confirm('Thay tiến độ trên máy này bằng bản sao lưu?')) return; S = Object.assign(defaultState(), d.state); save(); for (const k in PACKS) delete PACKS[k]; toast('Đã nhập sao lưu'); render(); } catch { toast('File sao lưu không hợp lệ'); } };
  $('#tpl').onclick = () => download('MQ-OnThi-mau-cau-hoi.csv', '﻿' + CSV_HEAD + '\n' + `${ex.subjects[0].id},,tn,"Nội dung câu hỏi",Phương án A,Phương án B,Phương án C,Phương án D,B,"Giải thích",Điều … Luật …\n`, 'text/csv');
  $('#csv').onchange = async e => { try { const n = importRows(parseCSV((await e.target.files[0].text()).replace(/^﻿/, ''))); save(); for (const k in PACKS) delete PACKS[k]; toast(`Đã thêm ${n} mục`); } catch (err) { toast(err.message || 'Không đọc được file'); } };
  $('#upd').onclick = async () => { if (navigator.serviceWorker?.controller) navigator.serviceWorker.controller.postMessage('refresh'); for (const k in PACKS) delete PACKS[k]; await loadCatalog(); toast('Đã tải lại nội dung mới nhất (cần có mạng)'); };
  $('#rst').onclick = () => { if (!confirm('Xóa toàn bộ tiến độ của kỳ thi này trên máy này?')) return; const pre = S.examId + '/'; ['srs', 'qlog', 'wrong', 'exLog'].forEach(k => Object.keys(S[k]).forEach(x => { if (x.startsWith(pre)) delete S[k][x]; })); S.exams = S.exams.filter(e => e.exam !== S.examId); save(); toast('Đã xóa'); };
});

/* ---------- khởi động ---------- */
$('#btnBack').onclick = () => history.length > 1 ? history.back() : (location.hash = '#/');
$('#btnSettings').onclick = () => { location.hash = '#/settings'; };
window.addEventListener('hashchange', render);
(async () => {
  load();
  try { await loadCatalog(); save(); render(); }
  catch (e) { view(`<div class="card"><b>Chưa tải được dữ liệu</b><p class="muted">Lần mở đầu tiên cần có mạng để tải nội dung về máy. Sau đó app chạy offline.</p></div>`); }
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
})();
