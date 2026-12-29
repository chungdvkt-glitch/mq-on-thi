/* MQ Ôn Thi — khung ôn thi đa chứng chỉ, chạy offline (PWA).
   Nội dung nằm trong data/: catalog.json liệt kê kỳ thi → môn → file gói câu hỏi.
   Thêm chứng chỉ mới = thêm 1 mục trong catalog.json + các file môn, không sửa code. */
'use strict';
const APP_VERSION = '1.6.0';
const STORE_KEY = 'mqonthi.v1';
const DAY = 86400000;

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
  const qs = byTopic(p.questions, tid);
  let good = 0, tot = qs.length;
  qs.forEach(q => { const l = S.qlog[uid(sid, 'q', q.id)]; if (l && l.last) good++; });
  const xs = byTopic(p.exercises, tid); tot += xs.length; xs.forEach(x => { const l = S.exLog[uid(sid, 'x', x.id)]; if (l && l.last === 1) good++; });
  return pct(good, tot);
}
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
  for (const [re, fn] of routes) { const m = h.match(re); if (m) { try { await fn(...m.slice(1).map(x => x && decodeURIComponent(x))); } catch (e) { console.error(e); view(`<div class="card"><b>Có lỗi</b><p class="muted">${esc(e.message)}</p><a class="btn" href="#/">Về trang chủ</a></div>`); } $('#app').focus({ preventScroll: true }); window.scrollTo(0, 0); return; } }
  location.hash = '#/';
}
const view = html => { $('#app').innerHTML = html; };
/* khối biểu tượng nổi trên ô */
const CHIP = { thue: '%', ketoan: 'Σ', wrong: '✕', stats: '↗', lich: '31', all: '★', qlt: 'QLT', hoadon: 'HĐ', gtgt: 'GTGT', tndn: 'DN', tncn: 'CN', hkd: 'HKD', ntnn: 'NT', khac: 'TTĐB', luatkt: 'Luật', nguyentac: 'VAS', tt99: '99', nghiepvu: 'N/C', bctc: 'BC' };
const chip = k => `<span class="chip3" aria-hidden="true">${CHIP[k] || esc(k)}</span>`;
const setTitle = t => { $('#title').textContent = t; };

/* ---------- trang chủ ---------- */
route(/^\/$/, async () => {
  const ex = exam(); setTitle(ex.short || ex.name);
  const dl = daysLeft(), done = S.days[todayKey()] || 0;
  let subj = '';
  for (const s of ex.subjects) {
    const p = await pack(s.id), m = mastery(p, s.id);
    subj += `<a class="tile" href="#/s/${s.id}">${chip(s.id)}<div class="row"><b>${esc(s.name)}</b><span class="small muted">${m}%</span></div><div class="bar"><i style="width:${m}%"></i></div><small>${p.questions.length} câu trắc nghiệm · ${p.exercises.length} bài tập tình huống · bài tự luận</small></a>`;
  }
  view(`
  <div class="card hero"><div class="coin" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><b>MQ</b></div><div class="hero-t">
    <div class="small">${esc(ex.name)}</div>
    ${dl !== null ? `<div class="big">${dl > 0 ? 'Còn ' + dl + ' ngày' : dl === 0 ? 'Hôm nay thi' : 'Đã qua ngày thi'}</div>` : `<div class="big">Chưa đặt ngày thi</div>`}
    <div class="small">Hôm nay đã làm ${done}/${S.dailyGoal} lượt</div>
    <div class="bar"><i style="width:${Math.min(100, pct(done, S.dailyGoal))}%"></i></div>
  </div></div>
  <h2>Môn thi</h2><div class="grid">${subj}</div>
  <h2>Ôn nhanh</h2>
  <div class="grid">
    <a class="tile" href="#/wrong">${chip('wrong')}<b>Sổ câu sai</b><small>${wrongList().length} câu cần làm lại</small></a>
    <a class="tile" href="#/lich/cai-dat">${chip('lich')}<b>Thời gian ôn</b><small>Tự đặt ngày ôn từng môn</small></a>
    <a class="tile" href="#/stats">${chip('stats')}<b>Tiến độ</b><small>Theo chuyên đề, lịch sử thi thử</small></a>
  </div>
  ${ex.note ? `<p class="small muted" style="margin-top:16px">${esc(ex.note)}</p>` : ''}`);
});

/* ---------- trang môn ---------- */
route(/^\/s\/([^/]+)$/, async sid => {
  const s = subjectMeta(sid), p = await pack(sid); setTitle(s.name);
  const t = s.exam || {};
  let topics = `<a class="tile" href="#/s/${sid}/all">${chip('all')}<div class="row"><b>Tất cả chuyên đề</b><span class="small muted">${mastery(p, sid)}%</span></div></a>`;
  for (const tp of p.topics) {
    const n = byTopic(p.questions, tp.id).length + byTopic(p.exercises, tp.id).length;
    if (!n && !byTopic(p.notes, tp.id).length) continue;
    const m = mastery(p, sid, tp.id);
    topics += `<a class="tile" href="#/s/${sid}/${tp.id}">${chip(tp.id)}<div class="row"><b>${esc(tp.name)}</b><span class="small muted">${m}%</span></div><div class="bar"><i style="width:${m}%"></i></div></a>`;
  }
  view(`<div class="card"><h1>${esc(s.name)}</h1><p class="muted small">${esc(s.scope || '')}</p>
  <p class="small">Đề tổng hợp cả môn: ${t.minutes || '?'} phút · ${t.mcq?.count || 0} câu trắc nghiệm + ${t.slots ? t.slots.length + ' bài tập tính toán (' + t.slots.map(x => esc(x.name)).join(', ') + ')' : 'tự luận'} · đạt từ ${t.pass || 50}/100. Muốn thi riêng một sắc thuế, chọn chuyên đề bên dưới rồi bấm Thi thử.</p>
  <a class="btn primary block" href="#/mock/${sid}">Thi thử tổng hợp cả môn</a></div>
  <h2>Chọn chuyên đề để học</h2><div class="grid">${topics}</div>`);
});

/* ---------- trang chuyên đề: 5 chế độ ---------- */
route(/^\/s\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid); setTitle(topicName(p, tid));
  const c = k => byTopic(p[k], tid).length, sum = await summary(sid), es = byTopic(await MQEssay.list(sid), tid).length;
  const m = (href, name, desc, n) => `<a class="tile" href="${href}"${n ? '' : ' style="opacity:.5"'}>${chip(name[0])}<b>${name}</b><small>${desc}</small></a>`;
  view(`<h1>${esc(topicName(p, tid))}</h1><div class="grid">
   ${m(`#/notes/${sid}/${tid}`, '1. Tóm tắt kiến thức', sum[tid] ? sum[tid].sections.length + ' mục: đối tượng, cách tính, thuế suất, thời hạn' : c('notes') + ' mục cần nhớ', c('notes'))}
   ${m(`#/quiz/${sid}/${tid}`, '2. Trắc nghiệm', c('questions') + ' câu, có giải thích', c('questions'))}
   ${m(`#/ex/${sid}/${tid}`, '3. Bài tập tình huống', c('exercises') + ' bài, nhập đáp án', c('exercises'))}
   ${m(`#/bt/${sid}/${tid}`, '4. Bài tập tự luận', es + ' bài, viết lời giải đầy đủ', es)}
   ${m(tid === 'all' ? `#/mock/${sid}` : `#/exam/${sid}/${tid}`, '5. Thi thử', tid === 'all' ? 'Đề tổng hợp cả môn' : 'Chỉ câu của chuyên đề này, đề sau không trùng đề trước', 1)}
  </div>`);
});

/* ---------- 1. tóm tắt ----------
   File khai ở trường "summary" của môn: {topics: {<chuyên đề>: {intro, ref, sections: [{h, items: []}]}}}.
   Trong items: **từ khóa**, ==mức tiền, tỷ lệ, thời hạn==. */
const SUMS = {};
async function summary(sid) {
  const key = S.examId + '/' + sid, f = (subjectMeta(sid) || {}).summary;
  if (!SUMS[key]) { try { SUMS[key] = f ? (await getJSON(f)).topics : {}; } catch (e) { return {}; } }
  return SUMS[key];
}
const mark = t => esc(t).replace(/==(.+?)==/g, '<mark>$1</mark>').replace(/\*\*(.+?)\*\*/g, '<b class="kw">$1</b>');
const noteCard = n => `<div class="card"><h3>${esc(n.title)}</h3><div class="pre">${esc(n.body)}</div>${n.ref ? `<div class="ref">Căn cứ: ${esc(n.ref)}</div>` : ''}${n.review ? '<div class="ref"><span class="badge">Cần duyệt lại</span></div>' : ''}</div>`;
route(/^\/notes\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
  const p = await pack(sid), sums = await summary(sid); setTitle('Tóm tắt');
  if (tid === 'all' && Object.keys(sums).length) {
    view('<h1>Tóm tắt kiến thức</h1><div class="grid">' + p.topics.filter(t => sums[t.id]).map(t => `<a class="tile" href="#/notes/${sid}/${t.id}"><b>${esc(t.name)}</b><small>${esc(sums[t.id].intro)}</small></a>`).join('') + '</div>');
    return;
  }
  const all = byTopic(p.notes, tid), s = sums[tid];
  if (!s) { view(`<h1>${esc(topicName(p, tid))}</h1>` + (all.map(noteCard).join('') || '<p class="muted">Chưa có nội dung.</p>')); return; }
  const list = all.filter(n => !n.pin).concat(all.filter(n => n.pin));
  view(`<h1>${esc(topicName(p, tid))}</h1>
  <div class="card hero"><div>${esc(s.intro)}</div><div class="ref">Căn cứ: ${esc(s.ref)}</div></div>
  <p class="small muted"><b class="kw">Chữ xanh</b> là từ khóa, <mark>nền vàng</mark> là mức tiền, tỷ lệ, thời hạn phải thuộc.</p>
  ${s.sections.map(x => `<div class="card"><h3>${esc(x.h)}</h3><ul class="sum">${x.items.map(i => `<li>${mark(i)}</li>`).join('')}</ul></div>`).join('')}
  ${list.length ? `<details class="card"><summary>Tra cứu chi tiết: ${list.length} ghi chú điều luật và bảng ngưỡng</summary>${list.map(noteCard).join('')}</details>` : ''}
  <div class="btn-row"><a class="btn" href="#/quiz/${sid}/${tid}">Làm trắc nghiệm</a><a class="btn primary" href="#/bt/${sid}/${tid}">Làm bài tự luận</a></div>`);
});

/* ---------- 2. trắc nghiệm ---------- */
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
/* đảo vị trí đáp án A, B, C, D (bản sao, không đổi câu gốc) */
function shuffleOpts(q) { const ix = shuffle(q.options.map((_, i) => i)); return { ...q, options: ix.map(i => q.options[i]), answer: ix.indexOf(q.answer) }; }
async function runQuiz(sid, list, title, back) {
  setTitle(title);
  let i = 0, right = 0; list = shuffle(list).map(shuffleOpts);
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

/* ---------- 3. bài tập tình huống ---------- */
function exCard(ex, vals, reveal) {
  const steps = ex.steps.map((s, i) => {
    let mark = '';
    if (reveal) { const ok = checkStep(s, vals[i]); mark = ok ? `<span class="badge green">Đúng</span>` : `<span class="badge">Đáp án: ${fmtNum(s.answer)}</span>`; }
    const ph = s.unit === 'TK' ? 'Số hiệu tài khoản, ví dụ 152' : s.unit === '%' ? 'Số %, ví dụ 17' : 'Nhập số, ví dụ 1.250.000';
    return `<label for="st${i}">${esc(s.label)} ${s.unit ? '(' + esc(s.unit) + ')' : ''}</label><div class="row" style="gap:6px"><input id="st${i}" ${s.unit === 'TK' ? '' : `data-num="${['%', 'ngày', 'năm'].includes(s.unit) ? 'le' : 'tien'}" autocomplete="off" `}inputmode="decimal" value="${esc(vals[i] ?? '')}" ${reveal ? 'disabled' : ''} placeholder="${ph}">${reveal || s.unit === 'TK' ? '' : `<button class="btn pm" data-pm="${i}" type="button" aria-label="Đổi dấu âm dương" style="min-width:44px;padding:8px">±</button>`}</div>${mark}`;
  }).join('');
  return `<div class="card"><h3>${esc(ex.title)}</h3><div class="pre">${esc(ex.prompt)}</div>${ex.review ? '<span class="badge">Cần duyệt lại</span>' : ''}${steps}${reveal ? `<div class="explain pre">${esc(ex.solution || '')}${ex.ref ? `<div class="ref">Căn cứ: ${esc(ex.ref)}</div>` : ''}</div>` : ''}</div>`;
}
/* Tự tách hàng nghìn khi gõ số: 160000000 -> 160.000.000; dấu phẩy là phần thập phân.
   Ô số (data-num): "tien" = số tiền, "le" = %, ngày, năm (gõ dấu chấm thì hiểu là phẩy thập phân).
   Ô viết tự luận (textarea.ans): chỉ tách số từ 6 chữ số, để không đụng năm 2026, tài khoản 33311, mã số thuế bắt đầu bằng 0. */
const group3 = d => d.replace(/\B(?=(\d{3})+$)/g, '.');
function formatNum(raw, kind) {
  let s = String(raw).replace(/[−–]/g, '-').replace(/[^\d.,-]/g, ''); const neg = s.startsWith('-') ? '-' : ''; s = s.replace(/-/g, '');
  if (kind === 'le' && !s.includes(',') && /^\d*\.\d{0,2}$/.test(s)) s = s.replace('.', ',');
  if ((s.match(/,/g) || []).length > 1 || (kind === 'tien' && /^[1-9][\d.]*,\d{3}$/.test(s))) s = s.replace(/,/g, '');
  s = s.replace(/\./g, ''); const k = s.indexOf(','), int = (k < 0 ? s : s.slice(0, k)).replace(/^0+(?=\d)/, '');
  return neg + group3(int) + (k < 0 ? '' : (int ? '' : '0') + s.slice(k));
}
function caretAfter(text, digits) { let i = 0, n = 0; while (i < text.length && n < digits) { if (/[\d,]/.test(text[i])) n++; i++; } return i; }
function onNumInput(ev) {
  const el = ev.target; if (!el || ev.isComposing) return;
  if (el.dataset && el.dataset.num) {
    const v = el.value, out = formatNum(v, el.dataset.num); if (out === v) return;
    const right = v.slice(el.selectionStart).replace(/[^\d,]/g, '').length, all = out.replace(/[^\d,]/g, '').length, end = right === 0;
    el.value = out; const c = end ? out.length : caretAfter(out, all - right); el.setSelectionRange(c, c);
  } else if (el.matches && el.matches('textarea.ans')) {
    const v = el.value, c = el.selectionStart; let a = c, b = c;
    while (a > 0 && /[\d.]/.test(v[a - 1])) a--; while (b < v.length && /[\d.]/.test(v[b])) b++;
    while (b > a && v[b - 1] === '.') b--; while (a < b && v[a] === '.') a++;
    const tok = v.slice(a, b), d = tok.replace(/\./g, ''), del = /^delete/.test(ev.inputType || '');
    if (c < a || c > b || !d || d[0] === '0' || /[,/\w]/.test(v[a - 1] || '') || v[b] === '/') return;
    if (!del && (ev.data || '').endsWith('.')) return;
    let out = tok;
    if (del) { if (tok.includes('.') && /^\d{1,3}(\.\d+)+$/.test(tok) && tok.split('.').slice(1).some(g => g.length !== 3)) out = d.length >= 6 || tok.split('.').length > 2 ? group3(d) : tok; }
    else if (d.length >= 6 && d.length <= 15 && (/^\d+$/.test(tok) || /^\d{1,3}(\.\d{3})*\.\d{1,4}$|^\d{1,3}(\.\d{1,4})+$/.test(tok) || (c < b && /^\d{4}(\.\d{3})+$/.test(tok)))) out = group3(d);
    if (out === tok) return;
    const left = v.slice(a, c).replace(/\./g, '').length; el.setRangeText(out, a, b, 'end'); const n = a + caretAfter(out, left); el.setSelectionRange(n, n);
  }
}
document.addEventListener('input', onNumInput); document.addEventListener('compositionend', onNumInput);
const parseNum = v => { if (v == null) return NaN; const s = String(v).trim().replace(/\s/g, ''); if (!s) return NaN; if (/^-?(\d{1,3}(\.\d{3})+|\d+)(,\d*)?$/.test(s)) return Number(s.replace(/\./g, '').replace(',', '.')); const t = /,\d{1,2}$/.test(s) ? s.replace(/\./g, '').replace(',', '.') : s.replace(/[.,](?=\d{3}(\D|$))/g, '').replace(',', '.'); return Number(t); };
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

/* 4. bài tập tự luận và 5. thi thử: xem essay.js */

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
  <div class="card"><h3>Lịch sử thi thử</h3>${ex.length ? `<table><tr><th>Ngày</th><th>Môn</th><th>Điểm</th><th>TN</th></tr>${ex.map(e => `<tr><td>${new Date(e.at).toLocaleDateString('vi-VN')}</td><td>${esc(e.tname || (subjectMeta(e.sid) || {}).name || e.sid)}</td><td>${e.score}</td><td>${e.mcq}</td></tr>`).join('')}</table>` : '<p class="muted small">Chưa có lần thi thử nào.</p>'}</div>`);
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
    if (type !== 'tn') return;
    { const opts = ['a', 'b', 'c', 'd'].map(c => r[ix(c)]).filter(x => x && x.trim()); const ans = 'ABCD'.indexOf((r[ix('dap_an')] || '').trim().toUpperCase()); if (opts.length < 2 || ans < 0) return; box.questions.push({ id, topic, q: r[ix('cau_hoi')], options: opts, answer: ans, explain: r[ix('giai_thich')], ref: r[ix('can_cu')] }); }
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
  <label for="goal">Mục tiêu mỗi ngày (lượt câu, bài)</label><input id="goal" type="number" min="5" max="500" value="${S.dailyGoal}"><div class="err" id="er"></div>
  <button class="btn primary block" style="margin-top:12px" id="sv">Lưu</button></div>
  <a class="tile" href="#/lich/cai-dat" style="margin-bottom:14px">${chip('lich')}<b>Cài đặt thời gian ôn từng môn</b><small>Từ ngày, đến ngày cho môn Thuế, Kế toán, luyện đề</small></a>
  <div class="card"><h3>Sao lưu và chuyển máy</h3><p class="small muted">Tiến độ lưu riêng trên từng máy. Xuất file trên máy này rồi nhập ở máy kia (gửi qua Zalo, AirDrop).</p>
  <div class="btn-row"><button class="btn" id="exp">Xuất sao lưu</button><label class="btn" style="margin:0;color:var(--ink)">Nhập sao lưu<input type="file" id="imp" accept=".json,application/json" hidden></label></div></div>
  <div class="card"><h3>Thêm câu hỏi hàng loạt</h3><p class="small muted">Tải file mẫu, mở bằng Excel, điền rồi lưu dạng CSV UTF-8 và nhập lại. Cột loai: tn (trắc nghiệm). Cột dap_an: A/B/C/D.</p><p class="small">${topicsHelp.join('<br>')}</p>
  <div class="btn-row"><button class="btn" id="tpl">Tải file mẫu</button><label class="btn" style="margin:0;color:var(--ink)">Nhập file CSV<input type="file" id="csv" accept=".csv,text/csv" hidden></label></div></div>
  <div class="card small muted">Phiên bản ${APP_VERSION} · Nội dung: ${esc(CATALOG.updated || '')}<br>Dữ liệu chỉ lưu trên máy này, không gửi đi đâu.<div class="btn-row"><button class="btn" id="upd">Kiểm tra cập nhật nội dung</button><button class="btn" id="rst">Xóa tiến độ kỳ thi này</button></div></div>`);
  $('#goal').oninput = () => { $('#er').textContent = ''; };
  $('#sv').onclick = () => { const g = +$('#goal').value; if (!(g >= 5 && g <= 500)) { $('#er').textContent = 'Mục tiêu từ 5 đến 500'; return; } S.examId = $('#ex').value; if ($('#dt').value) S.examDates[S.examId] = $('#dt').value; S.dailyGoal = g; save(); toast('Đã lưu'); render(); };
  $('#exp').onclick = () => download(`MQ-OnThi-saoluu-${todayKey()}.json`, JSON.stringify({ app: 'mqonthi', at: Date.now(), state: S }), 'application/json');
  $('#imp').onchange = async e => { try { const d = JSON.parse(await e.target.files[0].text()); if (d.app !== 'mqonthi') throw 0; if (!confirm('Thay tiến độ trên máy này bằng bản sao lưu?')) return; S = Object.assign(defaultState(), d.state); save(); for (const k in PACKS) delete PACKS[k]; toast('Đã nhập sao lưu'); render(); } catch { toast('File sao lưu không hợp lệ'); } };
  $('#tpl').onclick = () => download('MQ-OnThi-mau-cau-hoi.csv', '﻿' + CSV_HEAD + '\n' + `${ex.subjects[0].id},,tn,"Nội dung câu hỏi",Phương án A,Phương án B,Phương án C,Phương án D,B,"Giải thích",Điều … Luật …\n`, 'text/csv');
  $('#csv').onchange = async e => { try { const n = importRows(parseCSV((await e.target.files[0].text()).replace(/^﻿/, ''))); save(); for (const k in PACKS) delete PACKS[k]; toast(`Đã thêm ${n} mục`); } catch (err) { toast(err.message || 'Không đọc được file'); } };
  $('#upd').onclick = async () => { if (navigator.serviceWorker?.controller) navigator.serviceWorker.controller.postMessage('refresh'); for (const k in PACKS) delete PACKS[k]; for (const k in SUMS) delete SUMS[k]; MQEssay.reload(); await loadCatalog(); toast('Đã tải lại nội dung mới nhất (cần có mạng)'); };
  $('#rst').onclick = () => { if (!confirm('Xóa toàn bộ tiến độ của kỳ thi này trên máy này?')) return; const pre = S.examId + '/'; ['srs', 'qlog', 'wrong', 'exLog', 'esLog', 'esText', 'mock', 'examHist'].forEach(k => Object.keys(S[k] || {}).forEach(x => { if (x.startsWith(pre)) delete S[k][x]; })); S.exams = S.exams.filter(e => e.exam !== S.examId); save(); toast('Đã xóa'); };
});

/* ---------- khởi động ---------- */
$('#btnBack').onclick = () => history.length > 1 ? history.back() : (location.hash = '#/');
$('#btnSettings').onclick = () => { location.hash = '#/settings'; };
window.addEventListener('hashchange', render);
(async () => {
  load();
  try { await loadCatalog(); save(); render(); }
  catch (e) { view(`<div class="card"><b>Chưa tải được dữ liệu</b><p class="muted">Lần mở đầu tiên cần có mạng để tải nội dung về máy. Sau đó app chạy offline.</p></div>`); }
  if ('serviceWorker' in navigator) {
    // có bản mới: tự tải lại một lần để cả bộ file cùng phiên bản; đang làm bài thi thì chỉ báo
    let had = !!navigator.serviceWorker.controller, done = false;
    navigator.serviceWorker.addEventListener('controllerchange', () => {
      if (!had) { had = true; return; }
      if (done) return; done = true;
      if (document.querySelector('.timer, textarea.ans')) toast('Có bản mới, sẽ dùng từ lần mở app sau'); else location.reload();
    });
    navigator.serviceWorker.register('sw.js').then(r => r.update()).catch(() => {});
  }
})();
