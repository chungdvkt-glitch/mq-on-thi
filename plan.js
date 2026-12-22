/* MQ Ôn Thi — lịch học tự cài đặt.
   Nội dung: trường "plan" của kỳ thi trong data/catalog.json → {weekend, holidays, slots, ranges, tracks}.
   ranges: khoảng ngày mặc định của từng môn. Khoảng anh tự đặt lưu ở S.plan[<kỳ thi>].ranges = {<id>: {from, to}}.
   tracks[<id>] = {core, filler, tail}: core là các buổi học chính, filler lấp ngày thừa, tail để dành cuối khoảng.
   App tự rải lộ trình vào số ngày học của khoảng: thiếu ngày thì ghép buổi, thừa ngày thì thêm buổi luyện đề.
   Ngày đã học xong lưu theo NGÀY ở S.plan[<kỳ thi>].doneOn, nên đổi lịch không làm mất đánh dấu. */
'use strict';
(() => {
  let RAW = null, RAW_EXAM = null;
  const st = () => { S.plan = S.plan || {}; const s = (S.plan[S.examId] = S.plan[S.examId] || {}); s.busy = s.busy || []; s.doneOn = s.doneOn || {}; return s; };
  const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const today = () => iso(new Date());
  const vnDate = s => { const [y, m, d] = s.split('-'); return `${d}/${m}/${y}`; };
  const DOW = ['Chủ nhật', 'Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7'];
  const dow = s => DOW[new Date(s + 'T00:00:00').getDay()];

  function ranges(p) { const mine = st().ranges || {}; return p.ranges.map(r => ({ ...r, ...(mine[r.id] || {}) })); }
  function days(p, a, b) {
    const off = new Set((p.holidays || []).concat(st().busy)), wk = new Set(p.weekend || [0]), out = [];
    if (!a || !b || a > b) return out;
    for (let d = new Date(a + 'T00:00:00'), e = new Date(b + 'T00:00:00'); d <= e; d.setDate(d.getDate() + 1)) if (!wk.has(d.getDay()) && !off.has(iso(d))) out.push(iso(d));
    return out;
  }
  const uniq = a => [...new Set(a.filter(Boolean))];
  function spread(t, n) {
    const tail = n >= 5 ? t.tail.slice(-Math.min(t.tail.length, Math.floor(n / 5))) : [], m = n - tail.length, core = t.core; let out;
    if (core.length <= m) { out = core.slice(); for (let i = 0; out.length < m; i++) out.push(t.filler[i % t.filler.length]); }
    else out = [...Array(m)].map((_, i) => {
      const g = core.slice(Math.floor(i * core.length / m), Math.floor((i + 1) * core.length / m));
      return g.length === 1 ? g[0] : { phase: g[0].phase, topics: uniq(g.flatMap(x => x.topics)), do: [0, 1, 2, 3].map(k => uniq(g.map(x => x.do[k])).join(' + ')) };
    });
    return out.concat(tail);
  }
  async function plan() {
    const f = exam().plan; if (!f) return null;
    if (!RAW || RAW_EXAM !== S.examId) { RAW = await getJSON(f); RAW_EXAM = S.examId; }
    if (!RAW.tracks) return null;
    const list = [];
    ranges(RAW).forEach(r => { const ds = days(RAW, r.from, r.to); spread(RAW.tracks[r.id], ds.length).forEach((s, i) => list.push({ ...s, sid: s.sid || r.sid, rid: r.id, date: ds[i] })); });
    list.sort((a, b) => a.date < b.date ? -1 : 1);
    return { ...RAW, sessions: list };
  }
  const dates = p => p.sessions.map(s => s.date);
  const isDone = (p, i) => !!st().doneOn[p.sessions[i].date];

  function links(s) {
    if (!s.sid) return '';
    return s.topics.slice(0, 3).map(t => { const m = subjectMeta(s.sid); return t === 'all' ? `<a class="btn" href="#/mock/${s.sid}">Mở đề môn ${esc(m.name)}</a>` : `<a class="btn" href="#/s/${s.sid}/${t}" data-tn="${s.sid}|${t}">Mở chuyên đề</a>`; }).join('');
  }
  async function nameLinks() { for (const a of document.querySelectorAll('[data-tn]')) { const [sid, t] = a.dataset.tn.split('|'); a.textContent = 'Mở ' + topicName(await pack(sid), t); } }
  function sessionCard(p, i, big) {
    const s = p.sessions[i], done = isDone(p, i);
    const rows = s.do.map((t, j) => t ? `<div class="tl-line"><b>${esc(p.slots[j] || '')}</b><br>${esc(t)}</div>` : '').join('');
    return `<div class="card${big ? ' today' : ''}"><div class="row"><b>Buổi ${i + 1} · ${dow(s.date)} ${vnDate(s.date)}</b><span class="badge${done ? ' green' : ''}">${done ? 'Đã xong' : esc(s.phase)}</span></div>${rows}
      <div class="btn-row">${links(s)}</div>
      <div class="btn-row"><button class="btn primary" data-done="${s.date}">${done ? 'Bỏ đánh dấu xong' : 'Đánh dấu đã học xong'}</button>${big ? '<button class="btn gold" id="busy">Hôm nay bận</button>' : ''}</div></div>`;
  }
  function bindDone(after) {
    nameLinks();
    document.querySelectorAll('[data-done]').forEach(b => b.onclick = () => { const k = b.dataset.done, s = st(); if (s.doneOn[k]) delete s.doneOn[k]; else s.doneOn[k] = Date.now(); save(); after(); });
  }
  function markBusy(day) { const s = st(); if (!s.busy.includes(day)) s.busy.push(day); save(); toast('Đã nghỉ ' + vnDate(day) + '. Nội dung dồn vào các ngày còn lại'); }

  /* thẻ "Hôm nay học gì" trên trang chủ */
  let injecting = false;
  async function injectToday() {
    const home = () => (location.hash.slice(1) || '/') === '/';
    if (!home() || document.getElementById('plan-box') || injecting) return;
    injecting = true;
    try {
      const p = await plan().catch(() => null); const app = $('#app');
      if (!p || !app.querySelector('.hero') || !home() || document.getElementById('plan-box')) return;
      const t = today(), i = dates(p).indexOf(t); let html;
      if (i >= 0) html = sessionCard(p, i, true);
      else {
        const nx = p.sessions.findIndex(s => s.date > t);
        html = `<div class="card"><b>Hôm nay không có buổi học theo lịch</b><p class="small muted">${nx >= 0 ? `Buổi tiếp theo: ${dow(p.sessions[nx].date)} ${vnDate(p.sessions[nx].date)}, ${esc(p.sessions[nx].do[0])}.` : 'Đã hết lịch.'}</p></div>`;
      }
      app.querySelector('.hero').insertAdjacentHTML('afterend', `<div id="plan-box"><h2>Hôm nay học gì</h2>${html}</div>`);
      const again = () => { const a = document.getElementById('plan-box'); if (a) a.remove(); };
      bindDone(again);
      const b = document.getElementById('busy');
      if (b) b.onclick = () => { if (!confirm('Nghỉ hôm nay và dồn nội dung vào các ngày còn lại?')) return; markBusy(t); again(); };
    } finally { injecting = false; }
  }
  window.MQPlan = { plan, dates, isDone, iso };
  new MutationObserver(() => { if (!document.getElementById('plan-box')) injectToday(); }).observe(document.getElementById('app'), { childList: true, subtree: true });

  /* trang lịch: cài đặt khoảng ngày từng môn + danh sách buổi */
  route(/^\/lich(\/cai-dat)?$/, async cfg => {
    setTitle('Lịch học');
    if (!await plan()) { view('<p class="muted">Kỳ thi này chưa có lịch học.</p>'); return; }
    async function draw(open) {
      const p = await plan(), t = today(), s = st(), rs = ranges(p), N = p.sessions.length;
      const doneN = p.sessions.filter((_, i) => isDone(p, i)).length;
      const cnt = r => days(p, r.from, r.to).length;
      const form = rs.map(r => `<fieldset class="rng"><legend>${esc(r.name)}</legend><div class="two"><div><label for="f-${r.id}">Từ ngày</label><input type="date" id="f-${r.id}" value="${esc(r.from || '')}"></div><div><label for="t-${r.id}">Đến ngày</label><input type="date" id="t-${r.id}" value="${esc(r.to || '')}"></div></div><p class="small muted" id="n-${r.id}">${cnt(r)} ngày học</p></fieldset>`).join('');
      const list = p.sessions.map((x, i) => `<a class="tile${x.date === t ? ' now' : ''}" href="#/lich/${x.date}"><div class="row"><b>${dow(x.date).replace('Chủ nhật', 'CN')} ${vnDate(x.date)}</b><span class="badge${isDone(p, i) ? ' green' : ''}">${isDone(p, i) ? 'Xong' : esc(x.phase)}</span></div><small>${esc(x.do[0])}</small></a>`).join('');
      view(`<div class="card"><h1>${esc(p.title || 'Lịch học')}</h1><p class="small">${rs.filter(r => r.from && r.to).map(r => `<b>${esc(r.name)}</b>: ${vnDate(r.from)} – ${vnDate(r.to)}`).join('<br>')}</p>
        <p class="small muted">Đã xong ${doneN}/${N} buổi. Nghỉ Chủ nhật và ngày lễ.</p><div class="bar"><i style="width:${pct(doneN, N)}%"></i></div></div>
        <details class="card"${open ? ' open' : ''} id="cfg"><summary>Cài đặt thời gian ôn từng môn</summary>${form}
          <p class="small muted">Để trống cả hai ngày nếu không muốn xếp phần đó. Ít ngày thì app ghép buổi, nhiều ngày thì app thêm buổi luyện đề.</p>
          <div class="err" id="er" role="alert"></div><div class="btn-row"><button class="btn primary" id="svr">Lưu lịch</button><button class="btn" id="dfr">Về lịch mặc định</button></div></details>
        <details class="card"${s.busy.length && open ? ' open' : ''}><summary>Ngày bận</summary><label for="bd">Chọn ngày bận</label><input id="bd" type="date" value="${t}"><div class="btn-row"><button class="btn gold" id="addb">Thêm ngày bận</button></div>
        ${s.busy.length ? `<p class="small muted">Đã đánh dấu: ${s.busy.slice().sort().map(d => `${vnDate(d)} <a href="#" data-rm="${d}">bỏ</a>`).join(' · ')}</p>` : ''}</details>
        <h2>Các buổi học</h2><div class="grid" id="pl">${list || '<p class="muted">Chưa có buổi nào. Hãy đặt khoảng ngày ở trên.</p>'}</div>`);
      const read = () => rs.map(r => ({ ...r, from: $('#f-' + r.id).value, to: $('#t-' + r.id).value }));
      rs.forEach(r => ['f-', 't-'].forEach(k => { $('#' + k + r.id).onchange = () => { $('#er').textContent = ''; const x = read().find(y => y.id === r.id); $('#n-' + r.id).textContent = cnt(x) + ' ngày học'; }; }));
      $('#svr').onclick = () => {
        const v = read(), bad = m => { $('#er').textContent = m; };
        for (const r of v) {
          if (!r.from !== !r.to) return bad(`${r.name}: nhập đủ cả từ ngày và đến ngày, hoặc để trống cả hai.`);
          if (r.from && r.from > r.to) return bad(`${r.name}: ngày bắt đầu phải trước ngày kết thúc.`);
          if (r.from && !cnt(r)) return bad(`${r.name}: khoảng này không có ngày học nào (toàn ngày nghỉ hoặc ngày bận).`);
        }
        const on = v.filter(r => r.from).sort((a, b) => a.from < b.from ? -1 : 1);
        for (let i = 1; i < on.length; i++) if (on[i].from <= on[i - 1].to) return bad(`${on[i].name} trùng ngày với ${on[i - 1].name}. ${on[i].name} phải bắt đầu sau ${vnDate(on[i - 1].to)}.`);
        s.ranges = Object.fromEntries(v.map(r => [r.id, { from: r.from, to: r.to }])); save(); toast('Đã lưu lịch ôn'); draw(true);
      };
      $('#dfr').onclick = () => { delete s.ranges; save(); toast('Đã về lịch mặc định'); draw(true); };
      $('#addb').onclick = () => { const v = $('#bd').value; if (!v) return; markBusy(v); draw(); };
      document.querySelectorAll('[data-rm]').forEach(a => a.onclick = ev => { ev.preventDefault(); s.busy = s.busy.filter(d => d !== a.dataset.rm); save(); draw(); });
    }
    await draw(!!cfg);
  });
  route(/^\/lich\/(\d{4}-\d\d-\d\d)$/, async d => {
    setTitle('Buổi học');
    const draw = async () => { const p = await plan(), i = p ? dates(p).indexOf(d) : -1; if (i < 0) { view('<div class="card"><p>Ngày này không có buổi học.</p><a class="btn" href="#/lich">Về lịch học</a></div>'); return; } view(sessionCard(p, i, false) + '<a class="btn block" href="#/lich">Về lịch học</a>'); bindDone(draw); };
    await draw();
  });
  route(/^\/lich\/\d+$/, async () => { location.replace('#/lich'); });
})();
