/* MQ Ôn Thi — bài tập tự luận (viết lời giải) và thi thử (theo từng chuyên đề, hoặc tổng hợp cả môn).
   Nội dung tự luận: trường "essays" của môn trong data/catalog.json, trỏ tới file có mảng "essays".
   Bài viết lời giải: {id, topic, title, points, minutes, unit, prompt, asks: ["a) ..."], rubric: [{a, t, pts, key}], solution, ref}
     a = thứ tự câu hỏi (từ 0); key = dấu hiệu để app gợi ý ý đã có: số, hoặc chuỗi "cụm 1|cụm 2"; phải đủ mọi phần tử.
   Bài kiểu cũ có lines[{label, answer, pts, explain}] vẫn dùng được: app tự đổi thành barem.
   Không đổi id bài đã có vì điểm và lịch sử lưu theo id. */
'use strict';
(() => {
  const ES = {};
  /* Câu đã thuộc: làm đúng từ 3 lần trở lên, lần gần nhất đúng, tỷ lệ đúng từ 75%. */
  const MQMaster = window.MQMaster = {
    q: (sid, q) => { const l = S.qlog[uid(sid, 'q', q.id)]; return !!(l && l.last && l.ok >= 3 && l.ok / l.n >= 0.75); },
    x: (sid, x) => { const l = S.exLog[uid(sid, 'x', x.id)]; return !!(l && l.last === 1 && (l.ok || 0) >= 3); },
    e: (sid, e) => { const l = (S.esLog || {})[uid(sid, 'tl', e.id)]; return !!(l && l.n >= 3 && l.last >= e.points * 0.9); }
  };
  const f2 = n => Number(n).toLocaleString('vi-VN', { maximumFractionDigits: 3 });
  const round2 = x => Math.round(x * 100) / 100;
  const mmss = ms => { const t = Math.max(0, Math.ceil(ms / 1000)); return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };

  function normalize(e) {
    if (e.rubric) return e;
    return { ...e, asks: ['Trình bày lời giải: căn cứ, cách tính từng khoản và kết quả'], rubric: e.lines.map(l => ({ a: 0, t: `${l.label}: ${f2(l.answer)}${l.explain ? ' (' + l.explain + ')' : ''}`, pts: l.pts, key: l.answer ? [l.answer] : [] })) };
  }
  async function essays(sid) {
    const key = S.examId + '/' + sid;
    if (!ES[key]) { const f = (subjectMeta(sid) || {}).essays; ES[key] = f ? ((await getJSON(f)).essays || []).map(normalize) : []; }
    return ES[key];
  }
  window.MQEssay = { list: essays, reload() { for (const k in ES) delete ES[k]; } };

  /* ---------- gợi ý chấm: tìm con số và cụm từ của từng ý trong bài viết ---------- */
  const flat = s => String(s || '').toLowerCase().normalize('NFC').replace(/[–—−]/g, '-').replace(/\s+/g, ' ');
  function numbers(text) {
    const out = [];
    (String(text || '').match(/\d[\d.,]*/g) || []).forEach(m => {
      const s = m.replace(/[.,]+$/, '');
      out.push(Number(s.replace(/\./g, '').replace(',', '.')));             // 1.115,15
      if (/^\d+\.\d+$/.test(s)) out.push(Number(s));                         // 1115.15
      if (/^\d{1,3}(,\d{3})+(\.\d+)?$/.test(s)) out.push(Number(s.replace(/,/g, ''))); // 1,115.15
    });
    return out.filter(n => !isNaN(n));
  }
  function found(r, text) {
    if (!r.key || !r.key.length || !String(text || '').trim()) return false;
    const t = flat(text), ns = numbers(text);
    const near = (a, b) => Math.abs(a - b) <= Math.max(0.006, Math.abs(b) * 0.0005);
    return r.key.every(k => typeof k === 'number' ? ns.some(n => near(n, k) || near(n / 1e6, k)) : k.split('|').some(x => t.includes(flat(x))));
  }
  const suggest = (e, ans) => e.rubric.map(r => found(r, ans[r.a]));
  const sumPts = (e, tick) => round2(e.rubric.reduce((a, r, i) => a + (tick[i] ? r.pts : 0), 0));

  const logs = () => (S.esLog = S.esLog || {});
  const texts = () => (S.esText = S.esText || {});
  /* ghi điểm một lần làm; trả về hàm sửa điểm khi anh đổi dấu tích */
  function record(sid, e, score) {
    const L = logs(), k = uid(sid, 'tl', e.id), p = L[k] || {}, best = p.best || 0, n = (p.n || 0) + 1;
    const set = s => { L[k] = { best: Math.max(s, best), last: s, n, at: Date.now() }; };
    set(score); return set;
  }

  /* ---------- khung hiển thị ---------- */
  const head = e => `<div class="card"><h3>${esc(e.title)}</h3><p class="small muted">${f2(e.points)} điểm · gợi ý ${e.minutes} phút${e.unit ? ' · đơn vị: ' + esc(e.unit) : ''}</p><div class="pre">${esc(e.prompt)}</div>${e.review ? '<span class="badge">Cần duyệt lại</span>' : ''}</div>`;
  const answerBoxes = (e, ans, pre) => e.asks.map((q, i) => `<div class="card"><label class="ask" for="${pre}${i}">${esc(q)}</label><textarea class="ans" id="${pre}${i}" placeholder="Viết lời giải: căn cứ, lập luận, phép tính, kết luận…">${esc(ans[i] || '')}</textarea></div>`).join('');
  const readBoxes = (e, pre) => e.asks.map((_, i) => ($('#' + pre + i) || {}).value || '');
  const solution = e => `<div class="card"><h3>Lời giải mẫu</h3><div class="explain pre">${esc(e.solution || '')}${e.ref ? `<div class="ref">Căn cứ: ${esc(e.ref)}</div>` : ''}</div></div>`;
  function gradeHtml(e, ans, tick, pre) {
    return e.asks.map((q, a) => `<div class="card"><div class="ask">${esc(q)}</div><div class="small muted">Bài làm của anh</div><div class="mine">${ans[a] && ans[a].trim() ? esc(ans[a]) : '<span class="muted">Chưa viết.</span>'}</div><div class="small muted">Barem, tích các ý đã nêu đúng</div>` +
      e.rubric.map((r, i) => r.a !== a ? '' : `<div class="tl-line"><label class="tl-chk"><input type="checkbox" id="${pre}${i}" ${tick[i] ? 'checked' : ''}><span>${esc(r.t)} <span class="small muted">(${f2(round2(r.pts))}đ)</span></span></label></div>`).join('') + '</div>').join('');
  }
  const bindTicks = (e, tick, pre, onChange) => e.rubric.forEach((_, i) => { const c = $('#' + pre + i); if (c) c.onchange = () => { tick[i] = c.checked; onChange(); }; });
  const HINT = '<p class="small muted">App đã tích sẵn ý nào tìm thấy con số hoặc từ khóa trong bài viết. Đây chỉ là gợi ý: anh đối chiếu lời giải mẫu rồi sửa dấu tích cho đúng, điểm tự lưu.</p>';

  /* ---------- danh sách bài tự luận ---------- */
  const tile = (sid, e) => { const l = logs()[uid(sid, 'tl', e.id)], d = texts()[uid(sid, 'tl', e.id)]; return `<a class="tile" href="#/tl/${sid}/${encodeURIComponent(e.id)}"><div class="row"><b>${esc(e.title)}</b><span class="small muted">${f2(e.points)}đ</span></div><small>${e.minutes} phút · ${e.asks.length > 1 ? e.asks.length + ' câu hỏi · ' : ''}${l ? `lần gần nhất ${f2(l.last)}đ, cao nhất ${f2(l.best)}đ` : d && d.some(x => x.trim()) ? 'đang viết dở' : 'chưa làm'}</small></a>`; };
  route(/^\/bt\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
    const p = await pack(sid), list = byTopic(await essays(sid), tid); setTitle('Bài tập tự luận');
    view(`<h1>Bài tập tự luận: ${esc(topicName(p, tid))}</h1><p class="small muted">Viết lời giải đầy đủ như bài thi rồi chấm theo barem và đối chiếu lời giải mẫu. Bài viết dở được tự lưu trên máy.</p>` + (list.length ? `<div class="grid">${list.map(e => tile(sid, e)).join('')}</div>` : '<p class="muted">Chuyên đề này chưa có bài tự luận.</p>'));
  });
  route(/^\/tl$/, async () => {
    setTitle('Luyện đề');
    let mock = '', html = '';
    for (const s of exam().subjects) {
      const p = await pack(s.id), list = await essays(s.id);
      mock += `<a class="tile" href="#/mock/${s.id}"><b>Thi thử tổng hợp: ${esc(s.name)}</b><small>Đề mới mỗi lần · đã làm ${hist(s.id).n} đề</small></a>`;
      html += `<h2>Thi thử theo chuyên đề: ${esc(s.name)}</h2><div class="grid">` + p.topics.map(t => `<a class="tile" href="#/exam/${s.id}/${t.id}"><b>${esc(t.name)}</b><small>${byTopic(p.questions, t.id).length} câu trong ngân hàng · đã thi ${hist(s.id, t.id).n} đề</small></a>`).join('') + '</div>';
      for (const t of p.topics) { const l = byTopic(list, t.id); if (l.length) html += `<h2>Bài tự luận: ${esc(t.name)}</h2><div class="grid">${l.map(e => tile(s.id, e)).join('')}</div>`; }
    }
    view(`<h1>Luyện đề</h1><div class="grid">${mock}</div>${html}`);
  });

  /* ---------- làm một bài tự luận ---------- */
  route(/^\/tl\/([^/]+)\/([^/]+)$/, async (sid, id) => {
    setTitle('Bài tự luận');
    const e = (await essays(sid)).find(x => x.id === id);
    if (!e) { view('<p class="muted">Không tìm thấy bài.</p>'); return; }
    const key = uid(sid, 'tl', e.id), back = `#/bt/${sid}/${e.topic || 'all'}`;
    let timer = null, end = 0;
    const stop = () => { clearInterval(timer); timer = null; }; cleanup = stop;
    function write() {
      stop(); end = Date.now() + e.minutes * 60000; let warned = false, t0 = null;
      view(`<div class="row"><span class="small muted">Thời gian gợi ý còn lại</span><span class="timer" id="tm">${mmss(end - Date.now())}</span></div>` + head(e) + answerBoxes(e, texts()[key] || [], 'tv') + `<div class="err" id="er"></div><button class="btn primary block" id="chk">Nộp bài, xem barem và lời giải</button><div class="btn-row"><button class="btn" id="paper">Làm trên giấy, xem barem</button><button class="btn" id="clr">Xóa bài viết</button></div>`);
      const keep = () => { texts()[key] = readBoxes(e, 'tv'); save(); };
      cleanup = () => { stop(); clearTimeout(t0); if ($('#tv0')) keep(); };
      e.asks.forEach((_, i) => { $('#tv' + i).oninput = () => { $('#er').textContent = ''; clearTimeout(t0); t0 = setTimeout(keep, 600); }; });
      timer = setInterval(() => { const tm = $('#tm'); if (tm) tm.textContent = mmss(end - Date.now()); if (!warned && Date.now() >= end) { warned = true; toast('Hết thời gian gợi ý, anh vẫn viết tiếp được'); } }, 1000);
      $('#chk').onclick = () => { clearTimeout(t0); keep(); const a = texts()[key]; if (!a.some(x => x.trim())) { $('#er').textContent = 'Hãy viết lời giải trước khi nộp, hoặc chọn làm trên giấy.'; return; } grade(a); };
      $('#paper').onclick = () => { clearTimeout(t0); keep(); grade(e.asks.map(() => ''), true); };
      $('#clr').onclick = () => { if (!confirm('Xóa toàn bộ phần đã viết của bài này?')) return; delete texts()[key]; save(); cleanup = stop; clearTimeout(t0); write(); };
    }
    function grade(ans, paper) {
      stop(); cleanup = null;
      const tick = suggest(e, ans), set = record(sid, e, sumPts(e, tick)); bumpToday(); save();
      view(`<div class="card hero center"><div class="big"><span id="sc"></span>/${f2(e.points)}đ</div><b id="st"></b></div>${paper ? '<p class="small muted">Tích các ý anh đã làm đúng trên giấy, điểm tự lưu.</p>' : HINT}` + gradeHtml(e, ans, tick, 'ck') + solution(e) + `<div class="btn-row"><button class="btn" id="fix">Sửa bài viết</button><button class="btn" id="redo">Làm lại từ đầu</button><a class="btn primary" href="${back}">Danh sách bài</a></div>`);
      const show = () => { const s = sumPts(e, tick); $('#sc').textContent = f2(s); $('#st').textContent = s >= e.points * 0.5 ? 'Đạt từ 50% số điểm bài' : 'Dưới 50% số điểm bài'; };
      show(); bindTicks(e, tick, 'ck', () => { set(sumPts(e, tick)); save(); show(); }); window.scrollTo(0, 0);
      $('#fix').onclick = () => { write(); window.scrollTo(0, 0); };
      $('#redo').onclick = () => { delete texts()[key]; save(); write(); window.scrollTo(0, 0); };
    }
    write();
  });

  /* ---------- chọn câu cho đề: không trùng đề liền trước ----------
     S.examHist[<kỳ thi>/<môn>[/<chuyên đề>]] = {n: số đề đã tạo, q|x|e: {mã câu: đề gần nhất có câu đó}}.
     Lấy câu lâu chưa gặp nhất trước, nên câu của đề vừa rồi chỉ quay lại khi mọi câu khác đã dùng hết. */
  function hist(sid, tid) {
    S.examHist = S.examHist || {}; const k = S.examId + '/' + sid + (tid ? '/' + tid : '');
    if (!S.examHist[k]) {
      const h = S.examHist[k] = { n: 0, q: {}, x: {}, e: {} }, old = !tid && (S.mock || {})[k];
      if (old && old.n) { h.n = old.n; ['q', 'x', 'e'].forEach(t => (old[t] || []).forEach(id => { h[t][id] = old.n; })); }
    }
    return S.examHist[k];
  }
  function pick(sid, kind, arr, n, used) {
    const seen = kind === 'q' ? x => S.qlog[uid(sid, 'q', x.id)] : kind === 'x' ? x => S.exLog[uid(sid, 'x', x.id)] : x => logs()[uid(sid, 'tl', x.id)];
    const rank = x => (used[x.id] || 0) * 4 + (MQMaster[kind](sid, x) ? 2 : 0) + (seen(x) ? 1 : 0);
    return shuffle(arr).map(x => [rank(x), x]).sort((a, b) => a[0] - b[0]).slice(0, n).map(x => x[1]);
  }
  function pickByWeight(sid, list, n, weights, used) {
    if (!weights) return pick(sid, 'q', list, n, used);
    const g = {}; list.forEach(q => (g[q.topic] = g[q.topic] || []).push(q));
    const tot = Object.keys(g).reduce((a, t) => a + (weights[t] || 1), 0); let out = [];
    Object.keys(g).forEach(t => { out = out.concat(pick(sid, 'q', g[t], Math.round(n * (weights[t] || 1) / tot), used)); });
    if (out.length < n) out = out.concat(pick(sid, 'q', list.filter(q => !out.includes(q)), n - out.length, used));
    return shuffle(out).slice(0, n);
  }
  function commit(h, qs, parts) { h.n++; qs.forEach(q => { h.q[q.id] = h.n; }); parts.forEach(p => { h[p.t][p.e.id] = h.n; }); save(); }
  /* Đề tổng hợp có cấu trúc cố định (exam.slots trong catalog.json): mỗi ô là một bài tính toán của một sắc thuế với số điểm định sẵn.
     Bài đủ điều kiện: từ 3 điểm barem trở lên, ít nhất một nửa số điểm là ý ra con số, không gắn nhãn "Cần duyệt lại". */
  const isCalc = e => !e.review && e.points >= 3 && e.rubric.reduce((a, r) => a + (r.key && r.key.some(k => typeof k === 'number') ? r.pts : 0), 0) >= e.points * 0.5;
  /* quy đổi barem của bài sang số điểm trong đề; k dùng để ghi lịch sử theo thang điểm gốc của bài */
  function toSlot(e, slot, i) {
    const k = slot.points / e.rubric.reduce((a, r) => a + r.pts, 0);
    return { t: 'e', v: [], k, name: slot.name, e: { ...e, title: `Bài ${i + 1}. ${slot.name}: ${e.title}`, points: slot.points, rubric: e.rubric.map(r => ({ ...r, pts: r.pts * k })) } };
  }
  const minsBox = v => `<label for="mins">Thời gian làm bài (phút)</label><input id="mins" type="number" min="10" max="240" value="${v}"><div class="err" id="er"></div>`;
  function readMins() { const m = +$('#mins').value; if (!(m >= 10 && m <= 240)) { $('#er').textContent = 'Nhập số phút từ 10 đến 240'; return 0; } return m; }

  /* ---------- thi thử theo chuyên đề (sắc thuế) ---------- */
  route(/^\/exam\/([^/]+)$/, async sid => { location.replace('#/mock/' + sid); });
  route(/^\/exam\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
    if (tid === 'all') { location.replace('#/mock/' + sid); return; }
    const s = subjectMeta(sid), cfg = s.exam || {}, tc = cfg.topic || { counts: [20], minutes: 60, mcqPoints: 40, exercises: 2, essays: 1 };
    const p = await pack(sid), name = topicName(p, tid), qAll = byTopic(p.questions, tid), xAll = byTopic(p.exercises, tid), eAll = byTopic(await essays(sid), tid), h = hist(sid, tid); setTitle('Thi thử');
    const counts = tc.counts.filter(c => qAll.length >= c * 2); if (!counts.length) counts.push(Math.floor(qAll.length / 2));
    const xN = xAll.length >= tc.exercises * 2 ? tc.exercises : 0, eN = eAll.length >= tc.essays * 2 ? tc.essays : 0;
    const ptsMcq = xN || eN ? tc.mcqPoints : 100, unseen = qAll.filter(q => !h.q[q.id]).length;
    view(`<div class="card"><h1>Thi thử: ${esc(name)}</h1>
      <p>Đề chỉ gồm nội dung chuyên đề này: <span id="cn">${counts[0]}</span> câu trắc nghiệm (${ptsMcq} điểm)${xN ? ` + ${xN} bài tình huống` : ''}${eN ? ` + ${eN} bài tự luận` : ''}${xN || eN ? ` (${100 - ptsMcq} điểm)` : ''}. Đạt từ ${cfg.pass || 50}/100.</p>
      <p class="small muted">Đã thi ${h.n} đề. Ngân hàng ${qAll.length} câu, còn ${unseen} câu chưa ra ở các đề trước. Đề mới không lặp lại câu nào của đề liền trước; thứ tự câu và đáp án được đảo.</p>
      ${counts.length > 1 ? `<label for="cnt">Số câu trắc nghiệm</label><select id="cnt">${counts.map(c => `<option value="${c}">${c} câu</option>`).join('')}</select>` : ''}
      ${minsBox(xN || eN ? tc.minutes : 45)}<button class="btn primary block" style="margin-top:12px" id="go">Tạo đề mới và bắt đầu</button></div>`);
    if ($('#cnt')) $('#cnt').onchange = () => { $('#cn').textContent = $('#cnt').value; };
    $('#mins').oninput = () => { $('#er').textContent = ''; };
    $('#go').onclick = () => {
      const m = readMins(); if (!m) return;
      const qs = pick(sid, 'q', qAll, $('#cnt') ? +$('#cnt').value : counts[0], h.q);
      const parts = pick(sid, 'x', xAll, xN, h.x).map(e => ({ t: 'x', e, v: [] })).concat(pick(sid, 'e', eAll, eN, h.e).map(e => ({ t: 'e', e, v: [] })));
      commit(h, qs, parts); runExam({ sid, tid, name, qs, parts, minutes: m, ptsMcq, pass: cfg.pass || 50, again: `#/exam/${sid}/${tid}`, home: `#/s/${sid}/${tid}`, kind: 'chuyende' });
    };
  });

  /* ---------- thi thử tổng hợp cả môn ---------- */
  route(/^\/mock\/([^/]+)$/, async sid => {
    setTitle('Thi thử tổng hợp');
    const s = subjectMeta(sid), cfg = s.exam || {}, p = await pack(sid), es = await essays(sid), h = hist(sid);
    const mcqN = Math.min(cfg.mcq?.count || 30, p.questions.length), ptsMcq = cfg.mcq?.points ?? 30, target = cfg.essayPoints || 7;
    const slots = (cfg.slots || []).map(x => ({ ...x, list: byTopic(es, x.topic).filter(isCalc) })).filter(x => x.list.length);
    const tlText = slots.length ? `${slots.length} bài tập tự luận tính toán (${100 - ptsMcq} điểm): ${slots.map(x => `${x.name} ${x.points} điểm`).join(', ')}` : `phần tự luận viết lời giải (${100 - ptsMcq} điểm)`;
    view(`<div class="card"><h1>Thi thử tổng hợp: ${esc(s.name)}</h1>
      <p>${mcqN} câu trắc nghiệm mọi chuyên đề (${ptsMcq} điểm) + ${esc(tlText)}. Đạt từ ${cfg.pass || 50}/100.</p>
      <p class="small muted">Đã làm ${h.n} đề. Ngân hàng ${p.questions.length} câu trắc nghiệm, còn ${p.questions.filter(q => !h.q[q.id]).length} câu chưa ra ở các đề trước; ${slots.length ? 'bài tính toán: ' + slots.map(x => `${esc(x.name)} ${x.list.length} bài, còn ${x.list.filter(e => !h.e[e.id]).length} bài chưa ra`).join('; ') : es.length + ' bài tự luận'}. Đề mới không lặp lại câu của đề liền trước.</p>
      ${minsBox(cfg.minutes || 150)}<button class="btn primary block" style="margin-top:12px" id="go">Tạo đề mới và bắt đầu</button></div>`);
    $('#mins').oninput = () => { $('#er').textContent = ''; };
    $('#go').onclick = () => {
      const m = readMins(); if (!m) return;
      const qs = pickByWeight(sid, p.questions, mcqN, cfg.weights, h.q), parts = []; let pts = 0;
      slots.forEach((x, i) => { const e = pick(sid, 'e', x.list, 1, h.e)[0]; parts.push(toSlot(e, x, i)); });
      // môn chưa khai cấu trúc cố định: mỗi bài một chuyên đề khác nhau nếu được, đến khi đủ khoảng điểm của đề
      const order = slots.length ? [] : pick(sid, 'e', es, es.length, h.e).filter(e => h.e[e.id] !== h.n || h.n === 0), tp = new Set();
      for (const e of order.filter(e => !tp.has(e.topic) && tp.add(e.topic))) { if (pts >= target - 1) break; parts.push({ t: 'e', e, v: [] }); pts += e.points; }
      commit(h, qs, parts); runExam({ sid, name: s.name, qs, parts, minutes: m, ptsMcq: parts.length ? ptsMcq : 100, pass: cfg.pass || 50, again: `#/mock/${sid}`, home: '#/tl', kind: 'tonghop' });
    };
  });

  /* ---------- làm bài thi, chấm, xem lại ---------- */
  function runExam(o) {
    const { sid, parts, pass, ptsMcq } = o, qs = o.qs.map(shuffleOpts);
    const items = qs.map(q => ({ t: 'q', q, a: null, flag: false })).concat(parts.map(x => Object.assign(x, { flag: false })));
    let cur = 0; const end = Date.now() + o.minutes * 60000, left = () => Math.max(0, end - Date.now());
    const label = (x, k) => x.t === 'q' ? String(k + 1) : (x.t === 'x' ? 'BT' : 'TL') + (parts.filter(y => y.t === x.t).indexOf(x) + 1);
    const answered = x => x.t === 'q' ? x.a !== null : x.v.some(v => String(v || '').trim());
    function saveInputs() { const it = items[cur]; if (it.t === 'e') it.v = readBoxes(it.e, 'me'); if (it.t === 'x') it.v = it.e.steps.map((_, i) => ($('#st' + i) || {}).value || ''); }
    function draw() {
      const it = items[cur];
      const nav = items.map((x, k) => `<button data-k="${k}" class="${answered(x) ? 'done' : ''} ${x.flag ? 'flag' : ''} ${k === cur ? 'cur' : ''}">${label(x, k)}</button>`).join('');
      view(`<div class="row"><b>${esc(o.name)}</b><span class="timer" id="tm">${mmss(left())}</span></div><div class="qnav">${nav}</div>` +
        (it.t === 'q' ? qCard(it.q, it.a, false, `Câu ${cur + 1}/${qs.length}`) : it.t === 'x' ? exCard(it.e, it.v, false) : head(it.e) + answerBoxes(it.e, it.v, 'me')) +
        `<div class="btn-row"><button class="btn" id="prev">Trước</button><button class="btn gold" id="flag">${it.flag ? 'Bỏ đánh dấu' : 'Đánh dấu xem lại'}</button><button class="btn" id="nxt">Sau</button></div><button class="btn primary block" style="margin-top:10px" id="submit">Nộp bài</button>`);
      if (it.t === 'q') document.querySelectorAll('.opt').forEach(b => b.onclick = () => { it.a = +b.dataset.i; draw(); });
      if (it.t === 'x') bindPM();
      document.querySelectorAll('.qnav button').forEach(b => b.onclick = () => { saveInputs(); cur = +b.dataset.k; draw(); });
      $('#prev').onclick = () => { saveInputs(); if (cur > 0) cur--; draw(); window.scrollTo(0, 0); };
      $('#nxt').onclick = () => { saveInputs(); if (cur < items.length - 1) cur++; draw(); window.scrollTo(0, 0); };
      $('#flag').onclick = () => { saveInputs(); it.flag = !it.flag; draw(); };
      $('#submit').onclick = () => { saveInputs(); const blank = items.filter(x => !answered(x)).length; if (blank && !confirm(`Còn ${blank} phần chưa làm. Vẫn nộp bài?`)) return; finish(); };
    }
    function finish() {
      clearInterval(timer); cleanup = null;
      let ok = 0; qs.forEach((q, k) => { const r = items[k].a === q.answer; if (r) ok++; recordQ(sid, q, r); });
      const tot = parts.reduce((a, x) => a + (x.t === 'e' ? x.e.points : 1), 0);
      parts.forEach(x => {
        if (x.t === 'e') { x.tick = suggest(x.e, x.v); x.got = sumPts(x.e, x.tick); x.k = x.k || 1; x.set = record(sid, x.e, round2(x.got / x.k)); }
        else { x.got = scoreEx(x.e, x.v); const key = uid(sid, 'x', x.e.id), p = S.exLog[key] || {}; S.exLog[key] = { best: Math.max(x.got, p.best || 0), last: x.got, n: (p.n || 0) + 1, ok: (p.ok || 0) + (x.got === 1 ? 1 : 0) }; }
      });
      const got = () => parts.reduce((a, x) => a + x.got, 0);
      const total = () => Math.round((qs.length ? ok / qs.length * ptsMcq : 0) + (tot ? got() / tot * (100 - ptsMcq) : 0));
      const rec = { exam: S.examId, sid, at: Date.now(), score: total(), mcq: ok + '/' + qs.length, minutes: o.minutes, kind: o.kind }; if (o.tid) { rec.tid = o.tid; rec.tname = o.name; }
      S.exams.push(rec); save();
      const hasE = parts.some(x => x.t === 'e');
      const review = parts.map((x, k) => x.t === 'x' ? exCard(x.e, x.v, true) : head(x.e) + gradeHtml(x.e, x.v, x.tick, 'g' + k + '_') + solution(x.e)).join('') + qs.map((q, k) => qCard(q, items[k].a, true, `Câu ${k + 1}`)).join('');
      view(`<div class="card hero center"><div class="big"><span id="tt"></span>/100</div><b id="ps"></b> (mức đạt ${pass})<p class="small">Trắc nghiệm đúng ${ok}/${qs.length}${tot ? ` · Tự luận, bài tập <span id="gt"></span>/${f2(round2(tot))} điểm` : ''}</p>${parts.some(x => x.name) ? '<p class="small" id="gp"></p>' : ''}<div class="btn-row"><a class="btn" id="again" href="${o.again}">Làm đề khác</a><a class="btn primary" href="${o.home}">Xong</a></div></div>${hasE ? HINT : ''}<h2>Xem lại bài làm</h2>${review}`);
      const show = () => { rec.score = total(); $('#tt').textContent = rec.score; $('#ps').textContent = rec.score >= pass ? 'Đạt' : 'Chưa đạt'; if ($('#gt')) $('#gt').textContent = f2(round2(got())); if ($('#gp')) $('#gp').textContent = parts.map(x => `${x.name} ${f2(x.got)}/${f2(x.e.points)}`).join(' · '); };
      show(); $('#again').onclick = ev => { ev.preventDefault(); if (location.hash === o.again) render(); else location.hash = o.again; };
      parts.forEach((x, k) => { if (x.t === 'e') bindTicks(x.e, x.tick, 'g' + k + '_', () => { x.got = sumPts(x.e, x.tick); x.set(round2(x.got / x.k)); show(); save(); }); });
      window.scrollTo(0, 0);
    }
    const timer = setInterval(() => { const tm = $('#tm'); if (tm) tm.textContent = mmss(left()); if (!left()) { toast('Hết giờ, bài đã được nộp'); saveInputs(); finish(); } }, 1000);
    cleanup = () => clearInterval(timer);
    draw(); window.scrollTo(0, 0);
  }

  /* Trắc nghiệm theo chuyên đề: bỏ câu đã thuộc (vẫn cho làm cả nếu anh muốn) */
  routes.unshift([/^\/quiz\/([^/]+)\/([^/]+)$/, async (sid, tid) => {
    const p = await pack(sid), all = byTopic(p.questions, tid);
    if (!all.length) { view('<p class="muted">Chưa có câu hỏi.</p>'); return; }
    const rest = all.filter(q => !MQMaster.q(sid, q)), back = `#/s/${sid}/${tid}`;
    if (rest.length === all.length) { runQuiz(sid, all, 'Trắc nghiệm', back); return; }
    setTitle('Trắc nghiệm');
    view(`<div class="card"><h3>${esc(topicName(p, tid))}</h3><p>${all.length} câu, trong đó ${all.length - rest.length} câu anh đã làm đúng nhiều lần (đã thuộc).</p><div class="btn-row"><button class="btn primary" id="rest">Chỉ làm ${rest.length} câu chưa thuộc</button><button class="btn" id="all">Làm cả ${all.length} câu</button></div></div>`);
    $('#rest').onclick = () => rest.length ? runQuiz(sid, rest, 'Trắc nghiệm', back) : toast('Đã thuộc hết chuyên đề này');
    $('#all').onclick = () => runQuiz(sid, all, 'Trắc nghiệm', back);
  }]);
})();
