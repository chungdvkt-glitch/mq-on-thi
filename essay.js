/* MQ Ôn Thi — tab "Luyện đề":
   1) Ôn thi tổng hợp: đề ngẫu nhiên như đề thật (trắc nghiệm + bài tự luận), ưu tiên câu chưa gặp ở các lần trước.
   2) Bài tự luận: đề tự luận dài, chấm theo barem từng dòng.
   Nội dung tự luận: trường "essays" của môn trong data/catalog.json, trỏ tới file có mảng "essays".
   Mỗi bài: {id, title, points, minutes, unit, prompt, lines:[{label, answer, pts, explain, tol?}], solution, ref, review?}
   Không đổi id bài đã có vì điểm và lịch sử lưu theo id. */
'use strict';
(() => {
  const ES = {};
  /* Câu đã thuộc: làm đúng từ 3 lần trở lên, lần gần nhất đúng, tỷ lệ đúng từ 75%. Được bỏ khỏi đề và lượt ôn. */
  const MQMaster = window.MQMaster = {
    q: (sid, q) => { const l = S.qlog[uid(sid, 'q', q.id)]; return !!(l && l.last && l.ok >= 3 && l.ok / l.n >= 0.75); },
    x: (sid, x) => { const l = S.exLog[uid(sid, 'x', x.id)]; return !!(l && l.last === 1 && (l.ok || 0) >= 3); },
    e: (sid, e) => { const l = (S.esLog || {})[uid(sid, 'tl', e.id)]; return !!(l && l.n >= 3 && l.last >= e.points * 0.9); },
    pool(sid, arr, kind, need) { const f = arr.filter(x => !MQMaster[kind](sid, x)); return f.length >= need ? f : arr; }
  };
  async function essays(sid) {
    const key = S.examId + '/' + sid;
    if (!ES[key]) { const f = (subjectMeta(sid) || {}).essays; ES[key] = f ? ((await getJSON(f)).essays || []) : []; }
    return ES[key];
  }
  const logs = () => (S.esLog = S.esLog || {});
  const eNum = v => { const s = String(v ?? '').trim().replace(/\s/g, ''); return s ? Number(s.replace(/\./g, '').replace(',', '.')) : NaN; };
  const f2 = n => Number(n).toLocaleString('vi-VN', { maximumFractionDigits: 3 });
  const lineOk = (l, v) => { const n = eNum(v); return !isNaN(n) && Math.abs(n - l.answer) <= (l.tol ?? Math.max(0.0005, Math.abs(l.answer) * 0.001)); };
  const round2 = x => Math.round(x * 100) / 100;
  const essayScore = (e, vals) => round2(e.lines.reduce((a, l, i) => a + (lineOk(l, vals[i]) ? l.pts : 0), 0));
  function record(sid, e, score) { const L = logs(), k = uid(sid, 'tl', e.id), p = L[k] || {}; L[k] = { best: Math.max(score, p.best || 0), last: score, n: (p.n || 0) + 1, at: Date.now() }; }
  function css() {
    if (document.getElementById('tlcss')) return;
    const st = document.createElement('style'); st.id = 'tlcss';
    st.textContent = '.tl-line{border-top:1px solid rgba(0,0,0,.08);padding:10px 0}.tl-pts{float:right;font-size:12px;opacity:.7}.tl-chk{display:flex;gap:10px;align-items:flex-start;cursor:pointer}.tl-chk input{width:22px;height:22px;flex:none;margin-top:2px}';
    document.head.appendChild(st);
  }
  const mmss = ms => { const t = Math.max(0, Math.ceil(ms / 1000)); return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
  const essayHead = e => `<div class="card"><h3>${esc(e.title)}</h3><p class="small muted">${f2(e.points)} điểm · gợi ý ${e.minutes} phút · đơn vị: ${esc(e.unit || '')}</p><div class="pre">${esc(e.prompt)}</div>${e.review ? '<span class="badge">Cần duyệt lại</span>' : ''}</div>`;
  function essayRows(e, vals, reveal, pre) {
    return e.lines.map((l, i) => {
      let mark = '';
      if (reveal) mark = lineOk(l, vals[i]) ? `<span class="badge green">Đúng +${f2(l.pts)}đ</span>` : `<span class="badge">Đáp án: ${f2(l.answer)}</span>${l.explain ? `<div class="small muted">${esc(l.explain)}</div>` : ''}`;
      return `<div class="tl-line"><span class="tl-pts">${f2(l.pts)}đ</span><label for="${pre}${i}">${esc(l.label)}</label><input id="${pre}${i}" inputmode="decimal" value="${esc(vals[i] ?? '')}" ${reveal ? 'disabled' : ''} placeholder="Thập phân dùng dấu phẩy, ví dụ 174,4">${mark}</div>`;
    }).join('');
  }
  const solBlock = e => `<div class="explain pre">${esc(e.solution || '')}${e.ref ? `<div class="ref">Căn cứ: ${esc(e.ref)}</div>` : ''}</div>`;

  /* ---------- trang Luyện đề ---------- */
  route(/^\/tl$/, async () => {
    setTitle('Luyện đề'); css();
    let mock = '', html = '';
    for (const s of exam().subjects) {
      const p = await pack(s.id), list = await essays(s.id), m = mockState(s.id);
      mock += `<a class="tile" href="#/mock/${s.id}"><b>Ôn thi tổng hợp: ${esc(s.name)}</b><small>Đề mới mỗi lần · đã làm ${m.n || 0} đề · còn ${Math.max(0, p.questions.length - m.q.length)} câu trắc nghiệm chưa gặp</small></a>`;
      if (!list.length) continue;
      html += `<h2>Bài tự luận: ${esc(s.name)}</h2><div class="grid">` + list.map(e => {
        const l = logs()[uid(s.id, 'tl', e.id)];
        return `<a class="tile" href="#/tl/${s.id}/${encodeURIComponent(e.id)}"><div class="row"><b>${esc(e.title)}</b><span class="small muted">${f2(e.points)}đ</span></div><small>${e.minutes} phút · ${e.lines.length} dòng barem · ${l ? `lần gần nhất ${f2(l.last)}đ, cao nhất ${f2(l.best)}đ` : 'chưa làm'}</small></a>`;
      }).join('') + '</div>';
    }
    view(`<div class="card"><h1>Luyện đề</h1><p class="small muted">Ôn thi tổng hợp: app tự ghép đề như đề thật (trắc nghiệm + tự luận), ưu tiên câu và bài chưa gặp ở các lần trước, chỉ lặp lại khi đã dùng hết ngân hàng. Bài tự luận: luyện từng bài, chấm barem từng dòng.</p></div><h2>Ôn thi tổng hợp</h2><div class="grid">${mock}</div>` + html);
  });

  /* ---------- bài tự luận lẻ ---------- */
  route(/^\/tl\/([^/]+)\/([^/]+)$/, async (sid, id) => {
    css(); setTitle('Bài tự luận');
    const e = (await essays(sid)).find(x => x.id === id);
    if (!e) { view('<p class="muted">Không tìm thấy bài.</p>'); return; }
    const head = essayHead(e);
    let timer = null, end = 0, warned = false;
    const stop = () => { clearInterval(timer); timer = null; };
    cleanup = stop;
    function startClock() { end = Date.now() + e.minutes * 60000; warned = false; stop(); timer = setInterval(() => { const tm = $('#tm'); if (tm) tm.textContent = mmss(end - Date.now()); if (!warned && Date.now() >= end) { warned = true; toast('Hết thời gian gợi ý'); } }, 1000); }
    const clockBar = () => `<div class="row"><span class="small muted">Thời gian còn lại</span><span class="timer" id="tm">${mmss(end - Date.now())}</span></div>`;
    const result = score => `<div class="card hero center"><div class="big">${f2(score)}/${f2(e.points)}đ</div><b>${score >= e.points * 0.5 ? 'Đạt từ 50% số điểm bài' : 'Dưới 50% số điểm bài'}</b></div>`;
    const sol = () => `<div class="card"><h3>Lời giải</h3>${solBlock(e)}</div>`;
    const done = s => { record(sid, e, s); bumpToday(); save(); };
    function intro() {
      stop();
      view(head + `<div class="btn-row"><button class="btn" id="paper">Làm trên giấy, tự chấm</button><button class="btn primary" id="onapp">Làm trên app</button></div>`);
      $('#paper').onclick = () => { startClock(); paper(); };
      $('#onapp').onclick = () => { startClock(); onApp(); };
    }
    function onApp(vals = [], reveal = false) {
      const rows = essayRows(e, vals, reveal, 'tl');
      if (!reveal) {
        view(clockBar() + head + `<div class="card"><h3>Kết quả từng dòng (${esc(e.unit || '')})</h3>${rows}</div><div class="err" id="er"></div><button class="btn primary block" id="chk">Chấm bài</button>`);
        $('#chk').onclick = () => {
          const v = e.lines.map((_, i) => $('#tl' + i).value);
          if (v.some(x => !String(x).trim())) { $('#er').textContent = 'Hãy điền đủ các dòng, dòng không phát sinh ghi 0'; return; }
          stop(); onApp(v, true);
        };
      } else {
        const score = essayScore(e, vals); done(score);
        view(result(score) + `<div class="card">${rows}</div>` + sol() + `<div class="btn-row"><button class="btn" id="redo">Làm lại</button><a class="btn primary" href="#/tl">Danh sách</a></div>`);
        $('#redo').onclick = intro;
      }
    }
    function paper() {
      view(clockBar() + head + `<p class="small muted">Làm ra giấy như phòng thi: bảng nghiệp vụ, căn cứ, số tiền. Làm xong mới bấm xem barem.</p><button class="btn primary block" id="fin">Đã làm xong, xem barem</button>`);
      $('#fin').onclick = () => { stop(); grade(); };
    }
    function grade() {
      const rows = e.lines.map((l, i) => `<div class="tl-line"><label class="tl-chk"><input type="checkbox" id="ck${i}"><span><b>${esc(l.label)}: ${f2(l.answer)}</b> <span class="small muted">(${f2(l.pts)}đ)</span>${l.explain ? `<br><span class="small muted">${esc(l.explain)}</span>` : ''}</span></label></div>`).join('');
      view(head + `<div class="card"><h3>Barem: tích dòng làm đúng cả kết luận và số tiền</h3>${rows}<div class="row" style="margin-top:10px"><b>Điểm</b><b id="sc">0/${f2(e.points)}đ</b></div></div>` + sol() + `<button class="btn primary block" id="sv">Lưu điểm</button>`);
      const calc = () => round2(e.lines.reduce((a, l, i) => a + ($('#ck' + i).checked ? l.pts : 0), 0));
      e.lines.forEach((_, i) => { $('#ck' + i).onchange = () => { $('#sc').textContent = f2(calc()) + '/' + f2(e.points) + 'đ'; }; });
      $('#sv').onclick = () => { const s = calc(); done(s); view(result(s) + `<div class="btn-row"><button class="btn" id="redo">Làm lại</button><a class="btn primary" href="#/tl">Danh sách</a></div>`); $('#redo').onclick = intro; };
    }
    intro();
  });

  /* ---------- ôn thi tổng hợp ---------- */
  function mockState(sid) { S.mock = S.mock || {}; const k = S.examId + '/' + sid; return (S.mock[k] = S.mock[k] || { q: [], e: [], x: [], n: 0 }); }
  // Lấy n mục, ưu tiên mục chưa dùng; dùng hết thì bắt đầu vòng mới cho loại đó.
  function takeFresh(all, used, n, pick) {
    let fresh = all.filter(x => !used.includes(x.id));
    let out = pick(fresh, Math.min(n, fresh.length));
    if (out.length < n) { used.length = 0; const rest = all.filter(x => !out.includes(x)); out = out.concat(pick(rest, n - out.length)); }
    out.forEach(x => used.push(x.id));
    return out;
  }
  route(/^\/mock\/([^/]+)$/, async sid => {
    css(); setTitle('Ôn thi tổng hợp');
    const s = subjectMeta(sid), cfg = s.exam || {}, p = await pack(sid), es = await essays(sid), m = mockState(sid);
    const mcqN = Math.min(cfg.mcq?.count || 30, p.questions.length), ptsMcq = cfg.mcq?.points ?? 30, ptsEx = cfg.exercises?.points ?? 70;
    const target = (cfg.essayPoints || 7);
    view(`<div class="card"><h1>Ôn thi tổng hợp: ${esc(s.name)}</h1>
      <p>Mỗi lần bấm là một đề mới: ${mcqN} câu trắc nghiệm (${ptsMcq} điểm) + phần tự luận khoảng ${f2(target)} điểm theo thang đề thi, quy về ${ptsEx} điểm. Đạt từ ${cfg.pass || 50}/100.</p>
      <p class="small muted">Ngân hàng: ${p.questions.length} câu trắc nghiệm (đã thuộc ${p.questions.filter(q => MQMaster.q(sid, q)).length} câu, được bỏ khỏi đề; còn ${Math.max(0, p.questions.length - m.q.length)} câu chưa gặp), ${es.length} bài tự luận, ${p.exercises.length} bài tính toán ngắn. Đã làm ${m.n || 0} đề.</p>
      <label for="mins">Thời gian làm bài (phút)</label><input id="mins" type="number" min="10" max="240" value="${cfg.minutes || 150}"><div class="err" id="er"></div>
      <button class="btn primary block" style="margin-top:12px" id="go">Tạo đề mới và bắt đầu</button></div>`);
    $('#mins').oninput = () => { $('#er').textContent = ''; };
    $('#go').onclick = () => {
      const mins = +$('#mins').value; if (!(mins >= 10 && mins <= 240)) { $('#er').textContent = 'Nhập số phút từ 10 đến 240'; return; }
      const qs = takeFresh(MQMaster.pool(sid, p.questions, 'q', mcqN), m.q, mcqN, (arr, n) => pickWeighted(arr, n, cfg.weights));
      // phần tự luận: ưu tiên bài tự luận dài chưa gặp, bù bằng bài tính toán ngắn (mỗi bài tính 1 điểm thang đề)
      const parts = []; let pts = 0;
      const ePick = takeFresh(MQMaster.pool(sid, es, 'e', 2), m.e, Math.min(es.length, Math.max(1, Math.round(target / 3.5))), (arr, n) => shuffle(arr).slice(0, n));
      ePick.forEach(e => { if (pts < target) { parts.push({ t: 'e', e, v: [] }); pts += e.points; } });
      if (pts < target && p.exercises.length) {
        const need = Math.min(p.exercises.length, Math.ceil(target - pts));
        takeFresh(MQMaster.pool(sid, p.exercises, 'x', need), m.x, need, (arr, n) => shuffle(arr).slice(0, n)).forEach(x => { parts.push({ t: 'x', e: x, v: [] }); pts += 1; });
      }
      m.n = (m.n || 0) + 1; save();
      runMock(sid, s, qs, parts, mins, ptsMcq, ptsEx, cfg.pass || 50);
    };
  });
  function runMock(sid, s, qs, parts, minutes, ptsMcq, ptsEx, pass) {
    const items = qs.map(q => ({ t: 'q', q, a: null, flag: false })).concat(parts.map(x => Object.assign(x, { flag: false })));
    let cur = 0; const end = Date.now() + minutes * 60000;
    const left = () => Math.max(0, end - Date.now());
    const label = (x, k) => x.t === 'q' ? String(k + 1) : 'TL' + (k - qs.length + 1);
    const answered = x => x.t === 'q' ? x.a !== null : x.v.some(v => String(v || '').trim());
    function saveInputs() { const it = items[cur]; if (it.t === 'e') it.v = it.e.lines.map((_, i) => ($('#me' + i) || {}).value || ''); if (it.t === 'x') it.v = it.e.steps.map((_, i) => ($('#st' + i) || {}).value || ''); }
    function body(it) {
      if (it.t === 'q') return qCard(it.q, it.a, false, `Câu ${cur + 1}/${qs.length}`);
      if (it.t === 'x') return exCard(it.e, it.v, false);
      return essayHead(it.e) + `<div class="card"><h3>Kết quả từng dòng (${esc(it.e.unit || '')})</h3>${essayRows(it.e, it.v, false, 'me')}</div>`;
    }
    function draw() {
      const it = items[cur];
      const nav = items.map((x, k) => `<button data-k="${k}" class="${answered(x) ? 'done' : ''} ${x.flag ? 'flag' : ''} ${k === cur ? 'cur' : ''}">${label(x, k)}</button>`).join('');
      view(`<div class="row"><b>${esc(s.name)}</b><span class="timer" id="tm">${mmss(left())}</span></div><div class="qnav">${nav}</div>` + body(it) +
        `<div class="btn-row"><button class="btn" id="prev">Trước</button><button class="btn gold" id="flag">${it.flag ? 'Bỏ đánh dấu' : 'Đánh dấu xem lại'}</button><button class="btn" id="nxt">Sau</button></div><button class="btn primary block" style="margin-top:10px" id="submit">Nộp bài</button>`);
      if (it.t === 'q') document.querySelectorAll('.opt').forEach(b => b.onclick = () => { it.a = +b.dataset.i; draw(); });
      if (it.t === 'x') bindPM();
      document.querySelectorAll('.qnav button').forEach(b => b.onclick = () => { saveInputs(); cur = +b.dataset.k; draw(); });
      $('#prev').onclick = () => { saveInputs(); if (cur > 0) cur--; draw(); };
      $('#nxt').onclick = () => { saveInputs(); if (cur < items.length - 1) cur++; draw(); };
      $('#flag').onclick = () => { saveInputs(); it.flag = !it.flag; draw(); };
      $('#submit').onclick = () => { saveInputs(); const blank = items.filter(x => !answered(x)).length; if (blank && !confirm(`Còn ${blank} phần chưa làm. Vẫn nộp bài?`)) return; finish(); };
    }
    function finish() {
      clearInterval(timer); cleanup = null;
      let ok = 0; qs.forEach((q, k) => { const r = items[k].a === q.answer; if (r) ok++; recordQ(sid, q, r); });
      let got = 0, tot = 0;
      parts.forEach(x => {
        if (x.t === 'e') { const sc = essayScore(x.e, x.v); record(sid, x.e, sc); got += sc; tot += x.e.points; }
        else { const sc = scoreEx(x.e, x.v); const key = uid(sid, 'x', x.e.id), p = S.exLog[key] || {}; S.exLog[key] = { best: Math.max(sc, p.best || 0), last: sc, n: (p.n || 0) + 1, ok: (p.ok || 0) + (sc === 1 ? 1 : 0) }; got += sc; tot += 1; }
      });
      const total = Math.round((qs.length ? ok / qs.length * ptsMcq : 0) + (tot ? got / tot * ptsEx : 0));
      S.exams.push({ exam: S.examId, sid, at: Date.now(), score: total, mcq: ok + '/' + qs.length, minutes, kind: 'tonghop' }); save();
      const review = items.map((x, k) => x.t === 'q' ? qCard(x.q, x.a, true, `Câu ${k + 1}`) : x.t === 'x' ? exCard(x.e, x.v, true)
        : essayHead(x.e) + `<div class="card">${essayRows(x.e, x.v, true, 'rv' + k + '_')}<h3>Lời giải</h3>${solBlock(x.e)}</div>`).join('');
      view(`<div class="card hero center"><div class="big">${total}/100</div><b>${total >= pass ? 'Đạt' : 'Chưa đạt'}</b> (mức đạt ${pass})<p class="small">Trắc nghiệm đúng ${ok}/${qs.length} · Tự luận ${f2(round2(got))}/${f2(tot)} điểm thang đề</p><div class="btn-row"><a class="btn" href="#/mock/${sid}">Làm đề mới</a><a class="btn primary" href="#/tl">Về Luyện đề</a></div></div><h2>Xem lại bài làm</h2>${review}`);
    }
    const timer = setInterval(() => { const tm = $('#tm'); if (tm) tm.textContent = mmss(left()); if (!left()) { toast('Hết giờ, bài đã được nộp'); saveInputs(); finish(); } }, 1000);
    cleanup = () => clearInterval(timer);
    draw();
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
