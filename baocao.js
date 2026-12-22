/* MQ Ôn Thi — tab "Báo cáo": mức hoàn thành kế hoạch (ngày, tuần, tháng), lịch sử điểm,
   chuyên đề còn yếu và nút ôn bổ sung. Đồng thời nạp các gói câu bổ sung khai ở trường "extra" của môn. */
'use strict';
(() => {
  /* ---------- nạp gói câu bổ sung (catalog: subjects[].extra = [file, ...]) ---------- */
  const basePack = pack;
  pack = async function (sid) { // eslint-disable-line no-global-assign
    const p = await basePack(sid);
    if (!p._extra) p._extra = (async () => {
      for (const f of ((subjectMeta(sid) || {}).extra || [])) {
        try { const d = await getJSON(f); ['notes', 'cards', 'questions', 'exercises'].forEach(k => { if (d[k]) p[k] = p[k].concat(d[k]); }); } catch (e) { console.warn(e); }
      }
    })();
    await p._extra;
    return p;
  };

  const f2 = n => Number(n).toLocaleString('vi-VN', { maximumFractionDigits: 2 });
  const vn = s => { const [y, m, d] = s.split('-'); return `${d}/${m}`; };
  const addDays = (s, n) => { const d = new Date(s + 'T00:00:00'); d.setDate(d.getDate() + n); return MQPlan.iso(d); };
  function weekStart(s) { const d = new Date(s + 'T00:00:00'); const k = (d.getDay() + 6) % 7; d.setDate(d.getDate() - k); return MQPlan.iso(d); }
  const bar = (a, b) => `<div class="bar"><i style="width:${Math.min(100, pct(a, b))}%"></i></div>`;

  function planBlock(p) {
    if (!p || !window.MQPlan) return '<div class="card"><p class="muted">Kỳ thi này chưa có lịch học.</p></div>';
    const ds = MQPlan.dates(p), t = MQPlan.iso(new Date());
    if (!ds.length) return '<div class="card"><p class="muted">Chưa đặt khoảng ngày ôn. Vào tab Lịch học để cài đặt.</p></div>';
    const ws = weekStart(t), we = addDays(ws, 6), ms = t.slice(0, 8) + '01';
    const me = MQPlan.iso(new Date(+t.slice(0, 4), +t.slice(5, 7), 0));
    function range(a, b) {
      const idx = ds.map((d, i) => [d, i]).filter(([d]) => d >= a && d <= b);
      const due = idx.filter(([d]) => d <= t), ok = idx.filter(([, i]) => MQPlan.isDone(p, i));
      return { all: idx.length, due: due.length, ok: ok.length, okDue: due.filter(([, i]) => MQPlan.isDone(p, i)).length };
    }
    const day = range(t, t), wk = range(ws, we), mo = range(ms, me), tot = range(ds[0], ds[ds.length - 1]);
    const late = tot.due - tot.okDue;
    const row = (name, r, note) => `<div class="row small"><span><b>${name}</b> ${note}</span><span>${r.ok}/${r.all} buổi</span></div>${bar(r.ok, r.all || 1)}`;
    const acts = k => [...Array(k)].reduce((a, _, i) => a + (S.days[addDays(t, -i)] || 0), 0);
    return `<div class="card"><h3>Hoàn thành kế hoạch</h3>
      ${row('Hôm nay', day, day.all ? '' : '(không có buổi theo lịch)')}
      ${row('Tuần này', wk, `(${vn(ws)}–${vn(we)}, đến hôm nay cần xong ${wk.due})`)}
      ${row('Tháng này', mo, `(đến hôm nay cần xong ${mo.due})`)}
      ${row('Cả lộ trình', tot, `(đến hôm nay cần xong ${tot.due})`)}
      <p class="small ${late > 0 ? '' : 'muted'}" style="margin-top:8px">${late > 0 ? `<b>Đang chậm ${late} buổi so với lịch.</b> Bấm vào buổi trong tab Lịch học để đánh dấu xong, hoặc đánh dấu ngày bận để dời lịch.` : 'Đang đúng tiến độ.'}</p>
      <p class="small muted">Lượt làm câu, bài: 7 ngày qua ${acts(7)} · 30 ngày qua ${acts(30)}.</p></div>`;
  }

  function spark(scores) {
    if (scores.length < 2) return '';
    const W = 300, H = 70, n = scores.length, x = i => 10 + i * (W - 20) / (n - 1), y = v => H - 8 - v * (H - 16) / 100;
    const pts = scores.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(' ');
    return `<svg viewBox="0 0 ${W} ${H}" style="width:100%;height:auto;margin:6px 0" aria-label="Điểm các lần gần nhất"><line x1="10" x2="${W - 10}" y1="${y(50)}" y2="${y(50)}" stroke="currentColor" stroke-opacity=".25" stroke-dasharray="4 4"/><text x="${W - 10}" y="${y(50) - 3}" font-size="9" text-anchor="end" fill="currentColor" fill-opacity=".5">mức đạt 50</text><polyline fill="none" style="stroke:var(--green-2)" stroke-width="2" points="${pts}"/>${scores.map((v, i) => `<circle cx="${x(i)}" cy="${y(v)}" r="3" fill="${v >= 50 ? '#2e7d4f' : '#c0392b'}"/>`).join('')}</svg>`;
  }
  function scoreBlock() {
    const ex = S.exams.filter(e => e.exam === S.examId);
    let html = '';
    for (const s of exam().subjects) {
      const l = ex.filter(e => e.sid === s.id), sc = l.map(e => e.score);
      const avg = sc.length ? Math.round(sc.reduce((a, b) => a + b, 0) / sc.length) : 0;
      html += `<div class="card"><div class="row"><h3>${esc(s.name)}</h3><span class="small muted">${l.length} đề</span></div>${l.length ? `<p class="small">Gần nhất ${sc[sc.length - 1]} · trung bình ${avg} · cao nhất ${Math.max(...sc)} · đạt ${sc.filter(v => v >= 50).length}/${sc.length} lần</p>${spark(sc.slice(-20))}` : '<p class="small muted">Chưa làm đề nào.</p>'}</div>`;
    }
    const rows = ex.slice(-20).reverse().map(e => `<tr><td>${new Date(e.at).toLocaleDateString('vi-VN')}</td><td>${esc((subjectMeta(e.sid) || {}).name || e.sid)}</td><td>${e.kind === 'tonghop' ? 'Tổng hợp' : esc(e.tname || 'Thi thử')}</td><td><b>${e.score}</b></td><td>${esc(e.mcq || '')}</td></tr>`).join('');
    return html + (rows ? `<div class="card"><h3>20 lần làm đề gần nhất</h3><table><tr><th>Ngày</th><th>Môn</th><th>Loại</th><th>Điểm</th><th>TN đúng</th></tr>${rows}</table></div>` : '');
  }

  async function weakData(sid) {
    const p = await pack(sid), out = [];
    for (const t of p.topics) {
      const qs = p.questions.filter(q => q.topic === t.id); if (!qs.length) continue;
      let n = 0, ok = 0, seen = 0, wrongNow = 0, master = 0;
      qs.forEach(q => { const l = S.qlog[uid(sid, 'q', q.id)]; if (l) { seen++; n += l.n; ok += l.ok; if (!l.last) wrongNow++; } if (MQMaster.q(sid, q)) master++; });
      out.push({ t, qs, n, ok, seen, wrongNow, master, acc: n ? Math.round(ok * 100 / n) : null, cover: pct(seen, qs.length) });
    }
    return { p, list: out };
  }
  async function weakBlock() {
    let html = '';
    for (const s of exam().subjects) {
      const { list } = await weakData(s.id);
      const weak = list.filter(x => x.n >= 3 && x.acc < 70).sort((a, b) => a.acc - b.acc);
      const thin = list.filter(x => x.cover < 30 && !weak.includes(x)).sort((a, b) => a.cover - b.cover);
      const line = x => `<div class="tl-line"><div class="row"><b>${esc(x.t.name)}</b><span class="small">${x.acc === null ? 'chưa làm' : 'đúng ' + x.acc + '%'} · đã gặp ${x.seen}/${x.qs.length} câu${x.wrongNow ? ' · ' + x.wrongNow + ' câu đang sai' : ''}${x.master ? ' · ' + x.master + ' câu đã thuộc' : ''}</span></div>${bar(x.acc || 0, 100)}<div class="btn-row"><button class="btn" data-rv="${s.id}|${x.t.id}">Ôn bổ sung 20 câu</button><a class="btn" href="#/s/${s.id}/${x.t.id}">Học lại chuyên đề</a></div></div>`;
      const essays = await (async () => { try { const f = s.essays; if (!f) return []; return (await getJSON(f)).essays || []; } catch { return []; } })();
      const lowE = essays.filter(e => { const l = (S.esLog || {})[uid(s.id, 'tl', e.id)]; return l && l.last < e.points * 0.5; });
      html += `<div class="card"><h3>${esc(s.name)}</h3>
        ${weak.length ? '<p class="small"><b>Chuyên đề còn yếu (đúng dưới 70%)</b></p>' + weak.map(line).join('') : '<p class="small muted">Chưa có chuyên đề nào dưới 70% (cần làm ít nhất 3 lượt câu mỗi chuyên đề để đánh giá).</p>'}
        ${thin.length ? '<p class="small" style="margin-top:10px"><b>Chuyên đề mới làm ít (dưới 30% số câu)</b></p>' + thin.map(line).join('') : ''}
        ${lowE.length ? '<p class="small" style="margin-top:10px"><b>Bài tự luận dưới 50% điểm, nên làm lại</b></p>' + lowE.map(e => `<a class="tile" href="#/tl/${s.id}/${encodeURIComponent(e.id)}"><b>${esc(e.title)}</b><small>Lần gần nhất ${f2(S.esLog[uid(s.id, 'tl', e.id)].last)}/${f2(e.points)}đ</small></a>`).join('') : ''}
      </div>`;
    }
    return html;
  }
  async function reviewTopic(sid, tid) {
    const { list } = await weakData(sid), x = list.find(y => y.t.id === tid); if (!x) return;
    const k = q => uid(sid, 'q', q.id);
    const wrong = x.qs.filter(q => S.wrong[k(q)]), unseen = x.qs.filter(q => !S.qlog[k(q)]), rest = x.qs.filter(q => !wrong.includes(q) && !unseen.includes(q));
    const restN = rest.filter(q => !MQMaster.q(sid, q));
    const pick = shuffle(wrong).concat(shuffle(unseen), shuffle(restN.length ? restN : rest)).slice(0, 20);
    runQuiz(sid, pick, 'Ôn bổ sung: ' + x.t.name, '#/baocao');
  }

  route(/^\/baocao$/, async () => {
    setTitle('Báo cáo học tập');
    if (!document.getElementById('tlcss')) { const st = document.createElement('style'); st.id = 'tlcss'; st.textContent = '.tl-line{border-top:1px solid rgba(0,0,0,.08);padding:10px 0}.tl-pts{float:right;font-size:12px;opacity:.7}.tl-chk{display:flex;gap:10px;align-items:flex-start;cursor:pointer}.tl-chk input{width:22px;height:22px;flex:none;margin-top:2px}'; document.head.appendChild(st); }
    const p = window.MQPlan ? await MQPlan.plan().catch(() => null) : null;
    view(`<h1>Báo cáo học tập</h1>${planBlock(p)}<h2>Lịch sử điểm</h2>${scoreBlock()}<h2>Kiến thức còn yếu</h2><div id="weak"><p class="muted small">Đang tính…</p></div>
      <p class="small center"><a href="#/stats">Xem tiến độ theo chuyên đề (bản cũ)</a></p>`);
    $('#weak').innerHTML = await weakBlock();
    document.querySelectorAll('[data-rv]').forEach(b => b.onclick = () => { const [sid, tid] = b.dataset.rv.split('|'); reviewTopic(sid, tid); });
  });
})();
