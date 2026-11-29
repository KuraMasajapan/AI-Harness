const KIND = { tanbo: ['田んぼ', '#3a7bd5'], hatake: ['畑', '#8a5a2b'], bamboo: ['竹やぶ', '#3c6e47'], other: ['その他', '#777'] };
const api = (p, o) => fetch('/api' + p, o && { method: o.method || 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(o.body) }).then(r => r.json());

let regions = [], crops = [], sel = null, drawing = [], drawMode = false;
let maps = [], curMap = 1;
const svg = document.getElementById('ov'), panel = document.getElementById('panel');
const img = document.getElementById('img');

img.onload = () => {
  const w = Math.min(img.naturalWidth, 1100);
  img.style.width = w + 'px';
  svg.setAttribute('viewBox', `0 0 ${img.naturalWidth} ${img.naturalHeight}`);
};

async function load() {
  maps = await api('/maps');
  if (!maps.find(m => m.id === curMap)) curMap = maps[0]?.id || 1;
  renderTabs();
  img.src = maps.find(m => m.id === curMap)?.image || 'farm.png';
  regions = await api('/regions?map_id=' + curMap);
  crops = await api('/crops');
  sel = null;
  render();
}

function renderTabs() {
  const t = document.getElementById('mapTabs');
  t.innerHTML = maps.map(m => `<button data-id="${m.id}" ${m.id === curMap ? 'class="on"' : ''}>${m.name}</button>`).join('');
  t.querySelectorAll('button').forEach(b => b.onclick = () => { curMap = +b.dataset.id; load(); });
}

document.getElementById('addMapBtn').onclick = () => document.getElementById('mapFile').click();
document.getElementById('mapFile').onchange = async e => {
  const f = e.target.files[0];
  if (!f) return;
  const name = prompt('この圃場の名前（例: 上の田んぼ）', f.name.replace(/\.[^.]+$/, ''));
  if (!name) { e.target.value = ''; return; }
  const fd = new FormData();
  fd.append('name', name); fd.append('image', f);
  const r = await fetch('/api/maps', { method: 'POST', body: fd });
  const m = await r.json();
  curMap = m.id;
  e.target.value = '';
  load();
};
function pts(r) { return r.polygon.map(p => p.join(',')).join(' '); }

function render() {
  svg.innerHTML = '';
  if (drawMode && drawing.length) {
    const pl = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
    pl.setAttribute('points', drawing.map(p => p.join(',')).join(' '));
    pl.setAttribute('style', 'fill:rgba(80,160,255,.25);stroke:#4d9fff;stroke-dasharray:4');
    svg.appendChild(pl);
  }
  for (const r of regions) {
    const p = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
    p.setAttribute('points', pts(r));
    const c = KIND[r.kind]?.[1] || '#777';
    p.setAttribute('style', `fill:${c}44;stroke:${c};stroke-width:2;cursor:pointer`);
    if (sel === r.id) p.classList.add('selected');
    p.onclick = () => select(r.id);
    svg.appendChild(p);
  }
}

function select(id) {
  sel = id;
  render();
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
    document.getElementById('wlist').innerHTML = w.slice(0, 5).map(x => `<div class="log">${x.date} ${x.work_type} ${x.memo || ''}</div>`).join('');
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
  sel = null; regions = await api('/regions?map_id=' + curMap); render();
  panel.innerHTML = '<p style="color:#876">区画をクリックして選択</p>';
};

document.getElementById('drawBtn').onclick = () => {
  drawMode = !drawMode; drawing = [];
  document.getElementById('drawBtn').classList.toggle('on', drawMode);
  document.body.classList.toggle('draw', drawMode);
  panel.innerHTML = drawMode ? '<p>画像上をクリックして頂点を打ち、ダブルクリックで確定</p>' : '<p style="color:#876">区画をクリックして選択</p>';
  render();
};

svg.addEventListener('click', e => {
  if (!drawMode) return;
  const pt = toImg(e);
  drawing.push([Math.round(pt.x), Math.round(pt.y)]);
  render();
});
svg.addEventListener('dblclick', e => {
  if (!drawMode || drawing.length < 3) return;
  e.preventDefault();
  const poly = drawing; drawing = []; drawMode = false;
  document.getElementById('drawBtn').classList.remove('on');
  document.body.classList.remove('draw');
  render();
  panel.innerHTML = `<div class="sec"><b>新区画</b>
    <label>名前</label><input id="rname" placeholder="例: 上の田">
    <label>種類</label><select id="rkind"><option value="hatake">畑</option><option value="tanbo">田んぼ</option><option value="bamboo">竹やぶ</option><option value="other">その他</option></select>
    <label>畝の数</label><input id="rridge" type="number">
    <label>実面積㎡</label><input id="rarea" type="number">
    <button id="rsave">登録</button><button id="rcancel">取消</button></div>`;
  document.getElementById('rsave').onclick = async () => {
    const name = document.getElementById('rname').value.trim();
    if (!name) { alert('名前を入れてください'); return; }
    await api('/regions', { body: { map_id: curMap, name, kind: rkind.value, ridge_count: rridge.value ? +rridge.value : null, area_m2: rarea.value ? +rarea.value : null, polygon: poly } });
    panel.innerHTML = '<p style="color:#876">区画をクリックして選択</p>';
    load();
  };
  document.getElementById('rcancel').onclick = () => { panel.innerHTML = '<p style="color:#876">区画をクリックして選択</p>'; render(); };
});
function toImg(e) {
  const r = img.getBoundingClientRect();
  return { x: (e.clientX - r.left) * img.naturalWidth / r.width, y: (e.clientY - r.top) * img.naturalHeight / r.height };
}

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

load();
