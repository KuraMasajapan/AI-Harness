const KIND = { tanbo: ['田んぼ', '#3a7bd5'], hatake: ['畑', '#8a5a2b'], bamboo: ['竹やぶ', '#3c6e47'], other: ['その他', '#777'] };
const api = (p, o) => fetch('/api' + p, o && { method: o.method || 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(o.body) }).then(r => r.json());
const put = (p, body) => fetch('/api' + p, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }).then(r => r.json());

let maps = [], regions = [], crops = [], sel = null;
let drawMode = false, arrangeMode = false, drawing = [], drawMap = null;
const view = { x: 0, y: 0, k: 1 };
const mapEl = document.getElementById('map'), world = document.getElementById('world'), panel = document.getElementById('panel');
const NS = 'http://www.w3.org/2000/svg';

function applyView() { world.style.transform = `translate(${view.x}px,${view.y}px) scale(${view.k})`; }

async function load() {
  maps = await api('/maps');
  regions = await api('/regions');
  crops = await api('/crops');
  build();
}

function build() {
  world.innerHTML = '';
  for (const m of maps) {
    const d = document.createElement('div');
    d.className = 'm';
    d.style.left = (m.pos_x || 0) + 'px';
    d.style.top = (m.pos_y || 0) + 'px';
    d.dataset.mid = m.id;
    const im = document.createElement('img');
    im.src = m.image;
    im.draggable = false;
    im.onload = () => {
      im.style.width = im.naturalWidth * (m.pos_scale || 1) * (m.id === 1 ? 0.6 : 0.35) + 'px';
      const s = document.createElementNS(NS, 'svg');
      s.setAttribute('viewBox', `0 0 ${im.naturalWidth} ${im.naturalHeight}`);
      s.dataset.mid = m.id;
      s.addEventListener('click', e => onSvgClick(e, m.id, im));
      s.addEventListener('dblclick', e => onSvgDbl(e, m.id, im));
      d.appendChild(s);
      renderRegions(m.id);
    };
    const lb = document.createElement('div');
    lb.textContent = m.name;
    lb.style.cssText = 'position:absolute;top:-18px;left:0;font-size:12px;background:rgba(255,255,255,.75);padding:0 4px;border-radius:4px;';
    d.appendChild(im); d.appendChild(lb);
    world.appendChild(d);
  }
}

function renderRegions(mid) {
  const s = world.querySelector(`svg[data-mid="${mid}"]`);
  if (!s) return;
  s.innerHTML = '';
  if (drawMode && drawMap === mid && drawing.length) {
    const pl = document.createElementNS(NS, 'polygon');
    pl.setAttribute('points', drawing.map(p => p.join(',')).join(' '));
    pl.setAttribute('style', 'fill:rgba(80,160,255,.25);stroke:#4d9fff;stroke-dasharray:4');
    s.appendChild(pl);
  }
  for (const r of regions.filter(x => x.map_id === mid)) {
    const p = document.createElementNS(NS, 'polygon');
    p.setAttribute('points', r.polygon.map(q => q.join(',')).join(' '));
    const c = KIND[r.kind]?.[1] || '#777';
    p.setAttribute('style', `fill:${c}44;stroke:${c};stroke-width:2;cursor:pointer`);
    if (sel === r.id) p.classList.add('selected');
    p.onclick = () => select(r.id);
    s.appendChild(p);
  }
}
function renderAll() { maps.forEach(m => renderRegions(m.id)); }

// ---------- pan / zoom ----------
let pan = null;
mapEl.addEventListener('mousedown', e => {
  if (arrangeMode) return;
  pan = { x: e.clientX - view.x, y: e.clientY - view.y };
  mapEl.classList.add('panning');
});
window.addEventListener('mousemove', e => {
  if (!pan) return;
  view.x = e.clientX - pan.x; view.y = e.clientY - pan.y; applyView();
});
window.addEventListener('mouseup', () => { pan = null; mapEl.classList.remove('panning'); });
mapEl.addEventListener('wheel', e => {
  e.preventDefault();
  const f = e.deltaY < 0 ? 1.12 : 1 / 1.12;
  const r = mapEl.getBoundingClientRect();
  const mx = e.clientX - r.left, my = e.clientY - r.top;
  view.k = Math.min(4, Math.max(0.08, view.k * f));
  view.x = mx - (mx - view.x) * f;
  view.y = my - (my - view.y) * f;
  applyView();
}, { passive: false });

// ---------- arrange mode: drag maps to place ----------
document.getElementById('arrangeBtn').onclick = function () {
  arrangeMode = !arrangeMode;
  this.classList.toggle('on', arrangeMode);
  panel.innerHTML = arrangeMode ? '<p>配置モード: 画像をドラッグして位置を決める（離すと保存）</p>' : '<p style="color:#876">区画をクリックして選択</p>';
};
let mv = null;
world.addEventListener('mousedown', e => {
  if (!arrangeMode) return;
  const d = e.target.closest('.m');
  if (!d) return;
  e.preventDefault();
  mv = { d, id: +d.dataset.mid, sx: e.clientX, sy: e.clientY, ox: parseFloat(d.style.left), oy: parseFloat(d.style.top) };
});
window.addEventListener('mousemove', e => {
  if (!mv) return;
  mv.d.style.left = mv.ox + (e.clientX - mv.sx) / view.k + 'px';
  mv.d.style.top = mv.oy + (e.clientY - mv.sy) / view.k + 'px';
});
window.addEventListener('mouseup', () => {
  if (!mv) return;
  put('/maps/' + mv.id, { pos_x: parseFloat(mv.d.style.left), pos_y: parseFloat(mv.d.style.top) });
  mv = null;
});
world.addEventListener('click', e => {
  if (!arrangeMode) return;
  const d = e.target.closest('.m');
  if (!d) return;
  mapSettings(+d.dataset.mid);
});

function mapSettings(mid) {
  const m = maps.find(x => x.id === mid);
  if (!m) return;
  panel.innerHTML = `<div class="sec"><b>圃場設定</b>
    <label>名前</label><input id="mname" value="${m.name}">
    <label>大きさ</label><input id="mscl" type="range" min="0.3" max="3" step="0.05" value="${m.pos_scale || 1}">
    <button id="msave">保存</button>
    ${m.id === 1 ? '' : '<button class="danger" id="mdel">この画像を削除</button>'}
  </div>`;
  document.getElementById('msave').onclick = async () => {
    await put('/maps/' + mid, { name: document.getElementById('mname').value, pos_scale: +document.getElementById('mscl').value });
    load();
  };
  const del = document.getElementById('mdel');
  if (del) del.onclick = async () => {
    if (!confirm(`「${m.name}」とその区画を削除しますか?`)) return;
    await fetch('/api/maps/' + mid, { method: 'DELETE' });
    sel = null; load();
  };
}

// ---------- region draw ----------
document.getElementById('drawBtn').onclick = function () {
  drawMode = !drawMode; drawing = []; drawMap = null;
  this.classList.toggle('on', drawMode);
  document.body.classList.toggle('draw', drawMode);
  panel.innerHTML = drawMode ? '<p>画像上をクリックして頂点を打ち、ダブルクリックで確定</p>' : '<p style="color:#876">区画をクリックして選択</p>';
};

function onSvgClick(e, mid, im) {
  if (!drawMode) return;
  e.stopPropagation();
  const pt = toImg(e, im);
  if (drawMap !== mid) { drawing = []; drawMap = mid; }
  drawing.push([Math.round(pt.x), Math.round(pt.y)]);
  renderRegions(mid);
}
function onSvgDbl(e, mid, im) {
  if (!drawMode || drawMap !== mid || drawing.length < 3) return;
  e.preventDefault(); e.stopPropagation();
  const poly = drawing; drawing = []; drawMode = false; drawMap = null;
  document.getElementById('drawBtn').classList.remove('on');
  document.body.classList.remove('draw');
  renderRegions(mid);
  panel.innerHTML = `<div class="sec"><b>新区画</b>
    <label>名前</label><input id="rname" placeholder="例: 上の田">
    <label>種類</label><select id="rkind"><option value="hatake">畑</option><option value="tanbo">田んぼ</option><option value="bamboo">竹やぶ</option><option value="other">その他</option></select>
    <label>畝の数</label><input id="rridge" type="number">
    <label>実面積㎡</label><input id="rarea" type="number">
    <button id="rsave">登録</button><button id="rcancel">取消</button></div>`;
  document.getElementById('rsave').onclick = async () => {
    const name = document.getElementById('rname').value.trim();
    if (!name) { alert('名前を入れてください'); return; }
    await api('/regions', { body: { map_id: mid, name, kind: rkind.value, ridge_count: rridge.value ? +rridge.value : null, area_m2: rarea.value ? +rarea.value : null, polygon: poly } });
    regions = await api('/regions');
    panel.innerHTML = '<p style="color:#876">区画をクリックして選択</p>';
    renderAll();
  };
  document.getElementById('rcancel').onclick = () => { panel.innerHTML = '<p style="color:#876">区画をクリックして選択</p>'; renderAll(); };
}
function toImg(e, im) {
  const r = im.getBoundingClientRect();
  return { x: (e.clientX - r.left) * im.naturalWidth / r.width, y: (e.clientY - r.top) * im.naturalHeight / r.height };
}

// ---------- region detail ----------
function select(id) {
  sel = id; renderAll();
  const r = regions.find(x => x.id === id);
  const rc = crops.filter(c => c.region_id === id);
  panel.innerHTML = `
    <div class="sec">
      <b>${r.name}</b> <span class="tag" style="background:${KIND[r.kind]?.[1]}">${KIND[r.kind]?.[0] || r.kind}</span>
      <div style="font-size:11px;color:#887">畝 ${r.ridge_count ?? '—'} ・ ${r.area_m2 ?? '—'}㎡</div>
      <label>作付けを追加</label>
      <input id="cname" placeholder="品目名（例: ほうれん草）">
      <input id="cdate" type="date">
      <input id="cexp" placeholder="収穫見込みメモ">
      <button onclick="addCrop(${id})">登録</button>
      ${rc.map(c => `<div class="log">🌱 ${c.name} ${c.planted_on || ''} <a href="#" onclick="delCrop(${c.id});return false">×</a></div>`).join('')}
      <label>作業ログ</label>
      <input id="wdate" type="date">
      <select id="wtype"><option>植付け</option><option>水やり</option><option>除草</option><option>収穫</option><option>その他</option></select>
      <input id="wmemo" placeholder="メモ">
      <button onclick="addWork(${id})">記録</button>
      <div id="wlist"></div>
      <div class="sec"><button class="danger" onclick="delRegion(${id})">区画を削除</button></div>
    </div>`;
  api(`/work-logs?region_id=${id}`).then(w => {
    const el = document.getElementById('wlist');
    if (el) el.innerHTML = w.slice(0, 5).map(x => `<div class="log">${x.date} ${x.work_type} ${x.memo || ''}</div>`).join('');
  });
}
window.addCrop = async id => {
  const name = document.getElementById('cname').value.trim();
  if (!name) return;
  await api('/crops', { body: { region_id: id, name, planted_on: cdate.value, expected_harvest_note: cexp.value } });
  crops = await api('/crops'); select(id);
};
window.delCrop = async id => { await fetch('/api/crops/' + id, { method: 'DELETE' }); crops = await api('/crops'); select(sel); };
window.addWork = async id => {
  await api('/work-logs', { body: { date: wdate.value || new Date().toISOString().slice(0, 10), region_id: id, work_type: wtype.value, memo: wmemo.value } });
  select(id);
};
window.delRegion = async id => {
  if (!confirm('この区画と記録を削除しますか?')) return;
  await fetch('/api/regions/' + id, { method: 'DELETE' });
  sel = null; regions = await api('/regions'); renderAll();
  panel.innerHTML = '<p style="color:#876">区画をクリックして選択</p>';
};

// ---------- map upload ----------
document.getElementById('addMapBtn').onclick = () => document.getElementById('mapFile').click();
document.getElementById('mapFile').onchange = async e => {
  const f = e.target.files[0];
  if (!f) return;
  const fd = new FormData();
  fd.append('name', f.name.replace(/\.[^.]+$/, ''));
  fd.append('image', f);
  const r = await fetch('/api/maps', { method: 'POST', body: fd }).catch(err => { alert('アップロード失敗: ' + err); throw err; });
  if (!r.ok) { alert(`アップロード失敗 (${r.status})。画像が大きすぎる可能性があります`); e.target.value = ''; return; }
  const m = await r.json();
  if (!m.id) { alert('アップロード失敗: ' + JSON.stringify(m)); e.target.value = ''; return; }
  const rct = mapEl.getBoundingClientRect();
  await put('/maps/' + m.id, { pos_x: ((rct.width / 2 - view.x) / view.k) | 0, pos_y: ((rct.height / 2 - view.y) / view.k) | 0 });
  e.target.value = '';
  load();
};

// ---------- equipment ----------
document.getElementById('eqBtn').onclick = async () => {
  const p = document.getElementById('eqPanel');
  p.style.display = p.style.display === 'none' ? '' : 'none';
  if (p.style.display === 'none') return;
  const eq = await api('/equipment');
  const logs = await api('/maintenance-logs');
  p.innerHTML = `<b>農機具</b>
    <input id="eqname" placeholder="機具名"><input id="eqmodel" placeholder="型式">
    <button onclick="addEq()">登録</button>
    ${eq.map(x => `<div class="log">🚜 ${x.name} ${x.model || ''}</div>`).join('')}
    <div class="sec"><b>保守点検記録</b>
      <select id="meq">${eq.map(x => `<option value="${x.id}">${x.name}</option>`).join('')}</select>
      <input id="mdate" type="date"><input id="mwork" placeholder="作業内容"><input id="mmemo" placeholder="メモ">
      <button onclick="addMaint()">記録</button>
      ${logs.slice(0, 10).map(l => `<div class="log">${l.date} ${l.work_content || ''} ${l.memo || ''}</div>`).join('')}
    </div>`;
};
window.addEq = async () => { await api('/equipment', { body: { name: eqname.value, model: eqmodel.value } }); document.getElementById('eqBtn').click(); document.getElementById('eqBtn').click(); };
window.addMaint = async () => { await api('/maintenance-logs', { body: { equipment_id: +meq.value, date: mdate.value || new Date().toISOString().slice(0, 10), work_content: mwork.value, memo: mmemo.value } }); document.getElementById('eqBtn').click(); document.getElementById('eqBtn').click(); };

// ---------- init ----------
(async () => {
  await load();
  view.k = 0.85; view.x = 40; view.y = 40; applyView();
})();
