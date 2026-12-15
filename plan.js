/* MQ Ôn Thi — lịch học hằng ngày.
   Nội dung: trường "plan" của kỳ thi trong data/catalog.json, trỏ tới file {start, weekend, holidays, slots, sessions:[{phase, do:[4 ca]}]}.
   Ngày học tự tính: từ ngày bắt đầu, bỏ ngày nghỉ tuần, ngày lễ và các ngày anh đánh dấu bận (lưu trên máy).
   Bấm "Hôm nay bận" thì buổi hôm nay và mọi buổi sau dời sang ngày học kế tiếp. */
'use strict';
(() => {
  let PLAN = null, PLAN_EXAM = null;
  async function plan() {
    const f = exam().plan; if (!f) return null;
    if (!PLAN || PLAN_EXAM !== S.examId) { PLAN = await getJSON(f); PLAN_EXAM = S.examId; }
    return PLAN;
  }
  const st = () => { S.plan = S.plan || {}; return (S.plan[S.examId] = S.plan[S.examId] || { busy: [], done: {} }); };
  const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const today = () => iso(new Date());
  const vnDate = s => { const [y, m, d] = s.split('-'); return `${d}/${m}/${y}`; };
  const DOW = ['Chủ nhật', 'Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7'];
  function dates(p) {
    const off = new Set((p.holidays || []).concat(st().busy)), wk = new Set(p.weekend || [0]);
    const out = []; const d = new Date(p.start + 'T00:00:00'); d.setDate(d.getDate() - 1);
    for (let i = 0; i < p.sessions.length; i++) {
      do { d.setDate(d.getDate() + 1); } while (wk.has(d.getDay()) || off.has(iso(d)));
      out.push(iso(d));
    }
    return out;
  }
  function sessionCard(p, i, ds, big) {
    const s = p.sessions[i], k = i + 1, done = st().done[k];
    const rows = s.do.map((t, j) => t ? `<div class="tl-line"><b>${esc(p.slots[j] || '')}</b><br>${esc(t)}</div>` : '').join('');
    return `<div class="card${big ? ' hero' : ''}" id="${big ? 'plan-today' : 'pl' + k}"><div class="row"><b>Buổi ${k} · ${DOW[new Date(ds[i] + 'T00:00:00').getDay()]} ${vnDate(ds[i])}</b><span class="badge${done ? ' green' : ''}">${done ? 'Đã xong' : esc(s.phase)}</span></div>${rows}
      <div class="btn-row"><button class="btn" data-done="${k}">${done ? 'Bỏ đánh dấu xong' : 'Đánh dấu đã học xong'}</button>${big ? '<button class="btn gold" id="busy">Hôm nay bận, dời lịch</button>' : ''}</div></div>`;
  }
  function bindDone(after) {
    document.querySelectorAll('[data-done]').forEach(b => b.onclick = () => { const k = b.dataset.done, s = st(); if (s.done[k]) delete s.done[k]; else { s.done[k] = Date.now(); bumpToday(0); } save(); after(); });
  }
  function markBusy(day) { const s = st(); if (!s.busy.includes(day)) s.busy.push(day); save(); toast('Đã dời lịch: buổi ' + vnDate(day) + ' chuyển sang ngày học kế tiếp'); }

  /* thẻ "Hôm nay học gì" trên trang chủ */
  let injecting = false;
  async function injectToday() {
    if ((location.hash.slice(1) || '/') !== '/' || document.getElementById('plan-box') || injecting) return;
    injecting = true;
    try {
      const p = await plan().catch(() => null); const app = $('#app');
      if (!p || !app.firstElementChild || (location.hash.slice(1) || '/') !== '/' || document.getElementById('plan-box')) return;
      css(); const ds = dates(p), t = today(), i = ds.indexOf(t);
      let html;
      if (i >= 0) html = sessionCard(p, i, ds, true) + '<p class="small center"><a href="#/lich">Xem cả lịch học</a></p>';
      else {
        const nx = ds.findIndex(d => d > t);
        html = `<div class="card"><b>Hôm nay không có buổi học theo lịch</b><p class="small muted">${nx >= 0 ? `Buổi tiếp theo: buổi ${nx + 1}, ${DOW[new Date(ds[nx] + 'T00:00:00').getDay()]} ${vnDate(ds[nx])}.` : 'Đã hết lịch.'}</p><a class="btn" href="#/lich">Xem cả lịch</a></div>`;
      }
      app.insertAdjacentHTML('afterbegin', `<div id="plan-box">${html}</div>`);
      const rerender = () => { const a = document.getElementById('plan-box'); if (a) a.remove(); };
      bindDone(rerender);
      const b = document.getElementById('busy');
      if (b) b.onclick = () => { if (!confirm('Dời buổi hôm nay và toàn bộ lịch sau đó lùi một ngày học?')) return; markBusy(t); rerender(); };
    } finally { injecting = false; }
  }
  function css() {
    if (document.getElementById('tlcss')) return;
    const s = document.createElement('style'); s.id = 'tlcss';
    s.textContent = '.tl-line{border-top:1px solid rgba(0,0,0,.08);padding:10px 0}.tl-pts{float:right;font-size:12px;opacity:.7}.tl-chk{display:flex;gap:10px;align-items:flex-start;cursor:pointer}.tl-chk input{width:22px;height:22px;flex:none;margin-top:2px}';
    document.head.appendChild(s);
  }
  window.MQPlan = { plan, dates, state: st, iso };
  new MutationObserver(() => { if (!document.getElementById('plan-box')) injectToday(); }).observe(document.getElementById('app'), { childList: true });

  /* trang lịch đầy đủ */
  route(/^\/lich$/, async () => {
    setTitle('Lịch học'); css();
    const p = await plan(); if (!p) { view('<p class="muted">Kỳ thi này chưa có lịch học.</p>'); return; }
    function draw() {
      const ds = dates(p), t = today(), s = st();
      const doneN = Object.keys(s.done).length, cur = ds.findIndex(d => d >= t);
      const list = p.sessions.map((x, i) => `<a class="tile" href="#/lich/${i + 1}" style="${ds[i] === t ? 'outline:2px solid var(--gold-ink, #b8860b)' : ''}"><div class="row"><b>Buổi ${i + 1} · ${DOW[new Date(ds[i] + 'T00:00:00').getDay()].replace('Chủ nhật', 'CN')} ${vnDate(ds[i])}</b><span class="small ${s.done[i + 1] ? '' : 'muted'}">${s.done[i + 1] ? 'Xong' : esc(x.phase)}</span></div><small>${esc(x.do[0])}</small></a>`).join('');
      view(`<div class="card"><h1>${esc(p.title || 'Lịch học')}</h1><p class="small">Mỗi ngày 8:00–16:00, nghỉ chủ nhật và ngày lễ. Đã xong ${doneN}/${p.sessions.length} buổi · buổi cuối ${vnDate(ds[ds.length - 1])}.</p>
        <label for="bd">Đánh dấu một ngày bận (lịch từ ngày đó lùi lại)</label><input id="bd" type="date" value="${t}"><div class="btn-row"><button class="btn gold" id="addb">Thêm ngày bận</button></div>
        ${s.busy.length ? `<p class="small muted">Ngày bận đã đánh dấu: ${s.busy.slice().sort().map(d => `${vnDate(d)} <a href="#" data-rm="${d}">bỏ</a>`).join(' · ')}</p>` : ''}</div>
        <div class="grid" id="pl">${list}</div>`);
      $('#addb').onclick = () => { const v = $('#bd').value; if (!v) return; markBusy(v); draw(); };
      document.querySelectorAll('[data-rm]').forEach(a => a.onclick = ev => { ev.preventDefault(); s.busy = s.busy.filter(d => d !== a.dataset.rm); save(); draw(); });
      if (cur >= 0) { const el = document.querySelectorAll('#pl .tile')[cur]; if (el) setTimeout(() => el.scrollIntoView({ block: 'center' }), 50); }
    }
    draw();
  });
  route(/^\/lich\/(\d+)$/, async n => {
    setTitle('Buổi học'); css();
    const p = await plan(); const i = +n - 1; if (!p || !p.sessions[i]) { view('<p class="muted">Không có buổi này.</p>'); return; }
    const draw = () => { view(sessionCard(p, i, dates(p), false) + '<a class="btn" href="#/lich">Về lịch học</a>'); bindDone(draw); };
    draw();
  });
})();
