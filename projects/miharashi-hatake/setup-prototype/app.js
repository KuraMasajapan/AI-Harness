// みはらし畑 セットアップ試作
// 地図: Leaflet + 地理院タイル（出典明記で無料利用可）
// 候補区画: WAGRI 筆ポリゴンAPI（ベーシック・申込不要）+ OSM Overpass landuse=farmland

const state = {
  step: 0,
  base: null,               // {lat, lng}
  candidates: [],           // {id, latlngs, source}
  selected: new Map(),      // id -> {latlngs, source, name, kind, ridge, area_m2, elev}
  drawing: null,            // {latlngs: []}
};

const map = L.map('map').setView([35.0, 136.0], 6);
const std = L.tileLayer('https://cyberjapandata.gsi.go.jp/xyz/std/{z}/{x}/{y}.png',
  { maxZoom: 18, attribution: '<a href="https://maps.gsi.go.jp/development/ichiran.html">国土地理院</a>' }).addTo(map);
const photo = L.tileLayer('https://cyberjapandata.gsi.go.jp/xyz/seamlessphoto/{z}/{x}/{y}.jpg',
  { maxZoom: 18, attribution: '<a href="https://maps.gsi.go.jp/development/ichiran.html">国土地理院</a>' });
L.control.layers({ '地図': std, '空中写真': photo }).addTo(map);

const candLayer = L.layerGroup().addTo(map);
const selLayer = L.layerGroup().addTo(map);
const drawLayer = L.layerGroup().addTo(map);
let baseMarker = null;

const panel = document.getElementById('panel');
const toast = document.getElementById('toast');
const say = (msg, ms = 2500) => { toast.textContent = msg; toast.style.display = 'block';
  setTimeout(() => toast.style.display = 'none', ms); };

// ---------- helpers ----------
function polygonAreaM2(latlngs) {
  // equirectangular approximation, fine for field-size polygons
  const R = 6378137, rad = Math.PI / 180;
  const lat0 = latlngs.reduce((s, p) => s + p.lat, 0) / latlngs.length;
  const pts = latlngs.map(p => ({
    x: p.lng * rad * R * Math.cos(lat0 * rad),
    y: p.lat * rad * R,
  }));
  let a = 0;
  for (let i = 0; i < pts.length; i++) {
    const j = (i + 1) % pts.length;
    a += pts[i].x * pts[j].y - pts[j].x * pts[i].y;
  }
  return Math.abs(a / 2);
}

const fmtArea = m2 => m2 >= 10000 ? (m2 / 10000).toFixed(2) + ' ha' : Math.round(m2) + ' ㎡';

async function fetchElevation(lat, lng) {
  try {
    const r = await fetch(
      `https://cyberjapandata2.gsi.go.jp/general/dem/scripts/getelevation.php?lon=${lng}&lat=${lat}&outtype=JSON`);
    const j = await r.json();
    return j.elevation ?? null;
  } catch { return null; }
}

function centroid(latlngs) {
  return { lat: latlngs.reduce((s, p) => s + p.lat, 0) / latlngs.length,
           lng: latlngs.reduce((s, p) => s + p.lng, 0) / latlngs.length };
}

// ---------- data fetch ----------
async function fetchWagri(lat, lng, halfDeg = 0.02) {
  // WAGRI ID付与済み筆ポリゴン取得API v3 (ベーシック)。アクセストークンが必要
  // （WAGRI利用者登録で無料発行。未取得でもOSM/手描きで進められる）
  const token = localStorage.getItem('wagri_token') || '';
  if (!token) return [];
  const url = 'https://api.wagri2.net/basic/farmland/FieldPolygonID3/GetArea' +
    `?latl=${lat - halfDeg}&lngl=${lng - halfDeg}&lath=${lat + halfDeg}&lngh=${lng + halfDeg}&cmp=1`;
  const out = [];
  try {
    const j = await fetch(url, { headers: { 'X-Authorization': token },
      signal: AbortSignal.timeout(15000) }).then(r => {
      if (!r.ok) throw new Error('WAGRI ' + r.status);
      return r.json();
    });
    const feats = j.features || j.FeatureCollection?.features || [];
    for (const f of feats) {
      const geom = f.geometry;
      if (!geom || geom.type !== 'Polygon') continue;
      const latlngs = geom.coordinates[0].map(c => L.latLng(c[1], c[0]));
      out.push({ id: 'wagri-' + (f.properties?.field_id ?? f.id ?? out.length), latlngs, source: '筆ポリゴン' });
    }
  } catch (e) { console.warn('WAGRI fetch failed', e); }
  return out;
}

async function fetchOsm(lat, lng, m = 1500) {
  const q = `[out:json];way(around:${m},${lat},${lng})["landuse"~"farmland|meadow|orchard"];out geom;`;
  const out = [];
  const endpoints = [
    'https://overpass-api.de/api/interpreter',
    'https://overpass.kumi.systems/api/interpreter',
    'https://overpass.private.coffee/api/interpreter',
  ];
  for (const ep of endpoints) {
    try {
      const j = await fetch(ep,
        { method: 'POST', body: 'data=' + encodeURIComponent(q),
          signal: AbortSignal.timeout(15000) }).then(r => r.json());
      for (const el of j.elements || []) {
        if (el.type !== 'way' || !el.geometry) continue;
        const latlngs = el.geometry.map(g => L.latLng(g.lat, g.lon));
        if (latlngs.length < 3) continue;
        out.push({ id: 'osm-' + el.id, latlngs, source: 'OSM' });
      }
      break; // 成功したら他のミラーは試さない
    } catch (e) { console.warn('Overpass fetch failed', ep, e); }
  }
  return out;
}

// ---------- rendering ----------
function drawCandidates() {
  candLayer.clearLayers();
  for (const c of state.candidates) {
    const sel = state.selected.has(c.id);
    const p = L.polygon(c.latlngs, {
      color: sel ? '#2d6a4f' : '#5a7fb0',
      weight: sel ? 3 : 1.5,
      fillColor: sel ? '#52b788' : '#9db8d9',
      fillOpacity: sel ? 0.55 : 0.3,
    }).addTo(candLayer);
    p.bindTooltip(`${c.source} ${fmtArea(polygonAreaM2(c.latlngs))}`);
    p.on('click', () => {
      if (state.step !== 3 && state.step !== 4) return;
      if (state.selected.has(c.id)) {
        state.selected.delete(c.id);
      } else {
        const c2 = centroid(c.latlngs);
        state.selected.set(c.id, {
          latlngs: c.latlngs, source: c.source,
          name: '', kind: '畑', ridge: '', area_m2: polygonAreaM2(c.latlngs),
          elev: null, _elevLat: c2.lat, _elevLng: c2.lng,
        });
      }
      drawCandidates();
    });
  }
}

function drawDrawLayer() {
  drawLayer.clearLayers();
  if (state.drawing && state.drawing.latlngs.length) {
    L.polyline(state.drawing.latlngs, { color: '#c0392b', weight: 2 }).addTo(drawLayer);
    state.drawing.latlngs.forEach(p => L.circleMarker(p, { radius: 5, color: '#c0392b' }).addTo(drawLayer));
  }
}

// ---------- steps ----------
const KINDS = ['田んぼ', '畑', '竹やぶ', 'その他'];

function render() {
  const s = state.step;
  if (s === 0) {
    panel.innerHTML = `
      <h1>みはらし畑 — はじめの設定</h1>
      <div class="step">自分の田畑を地図から登録します（試作：ステップ0〜7）</div>
      <button class="primary" onclick="goStep(1)">はじめる</button>`;
  } else if (s === 1) {
    panel.innerHTML = `
      <h1>ステップ1: 拠点の位置</h1>
      <div class="step">家のある場所を地図上でタップしてください</div>
      <div class="hint">GPSで取る場合 → <button onclick="locate()">現在地を使う</button></div>
      <div class="hint">WAGRIトークン（任意・あると筆ポリゴン候補が出る）:<br>
        <input type="text" id="wagri_token" value="${localStorage.getItem('wagri_token') || ''}"
          placeholder="WAGRI利用者登録で無料発行" onchange="localStorage.setItem('wagri_token',this.value)"></div>`;
  } else if (s === 2) {
    panel.innerHTML = `<h1>ステップ2: 周辺の農地を取得中…</h1>
      <div class="step">筆ポリゴン / OSM から候補を探しています</div>`;
  } else if (s === 3 || s === 4) {
    const n = state.candidates.length;
    panel.innerHTML = `
      <h1>ステップ3-4: 自分の田畑を選ぶ</h1>
      <div class="step">候補 ${n}件 — 地図上の区画をタップで選択/解除（現在 ${state.selected.size}件）</div>
      <div class="hint">${n === 0 ? '候補が見つかりませんでした。手描きで登録してください。' : ''}</div>
      <button onclick="startDraw()">＋ 区画を手描き追加</button>
      ${state.drawing ? '<button class="primary" onclick="finishDraw()">描き終わる</button><button onclick="cancelDraw()">やめる</button>' : ''}
      <hr style="border:none;border-top:1px solid #ddd;margin:8px 0">
      <button class="primary" onclick="goStep(5)" ${state.selected.size ? '' : 'disabled'}>次へ（属性入力）</button>`;
  } else if (s === 5) {
    const rows = [...state.selected.entries()].map(([id, a]) => `
      <tr class="area-item">
        <td><input type="text" placeholder="例: 上の田" value="${a.name}"
          onchange="upd('${id}','name',this.value)"></td>
        <td><select onchange="upd('${id}','kind',this.value)">
          ${KINDS.map(k => `<option ${k === a.kind ? 'selected' : ''}>${k}</option>`).join('')}</select></td>
        <td><input type="number" min="0" style="width:56px" placeholder="畝" value="${a.ridge}"
          onchange="upd('${id}','ridge',this.value)"></td>
        <td>${fmtArea(a.area_m2)}</td>
        <td><button onclick="delArea('${id}')">削除</button></td>
      </tr>`).join('');
    panel.innerHTML = `
      <h1>ステップ5: 区画の属性</h1>
      <div class="hint">名前・種類・畝数（畑のみ）。面積はポリゴンから自動計算。あとで編集できます。</div>
      <table><tr><th>名前</th><th>種類</th><th>畝数</th><th>面積</th><th></th></tr>${rows}</table>
      <br>
      <button onclick="goStep(3)">戻る</button>
      <button class="primary" onclick="goStep(7)">次へ（プレビュー）</button>`;
  } else if (s === 7) {
    const rows = [...state.selected.values()].map(a =>
      `<tr><td>${a.name || '(無名)'}</td><td>${a.kind}</td><td>${fmtArea(a.area_m2)}</td>
        <td>${a.elev !== null ? a.elev + ' m' : '取得中…'}</td></tr>`).join('');
    panel.innerHTML = `
      <h1>ステップ7: 俯瞰図プレビュー</h1>
      <div class="step">拠点を中心に ${state.selected.size} 区画を登録します。標高差の確認:</div>
      <table><tr><th>名前</th><th>種類</th><th>面積</th><th>標高</th></tr>${rows}</table>
      <br>
      <button onclick="goStep(5)">戻る</button>
      <button class="primary" onclick="finish()">これで開始</button>`;
  } else if (s === 8) {
    panel.innerHTML = `
      <h1>セットアップ完了</h1>
      <div class="step">拠点 + ${state.selected.size}区画を登録しました（この画面がメイン俯瞰図の起点）</div>
      <button onclick="reset()">最初からやり直す</button>`;
  }
}

function goStep(s) {
  state.step = s;
  if (s === 2) { render(); doFetch(); return; }
  if (s === 3 || s === 4) drawCandidates();
  if (s === 7) { preview(); }
  render();
}

function upd(id, key, val) { const a = state.selected.get(id); if (a) a[key] = val; }
function delArea(id) { state.selected.delete(id); drawCandidates(); render(); }

function locate() {
  navigator.geolocation?.getCurrentPosition(
    pos => setBase(pos.coords.latitude, pos.coords.longitude),
    () => say('現在地を取得できませんでした'));
}

function setBase(lat, lng) {
  state.base = { lat, lng };
  if (baseMarker) baseMarker.remove();
  baseMarker = L.marker([lat, lng]).addTo(map).bindTooltip('拠点').openTooltip();
  map.setView([lat, lng], 16);
  goStep(2);
}

async function doFetch() {
  const { lat, lng } = state.base;
  const [w, o] = await Promise.all([fetchWagri(lat, lng), fetchOsm(lat, lng)]);
  state.candidates = [...w, ...o];
  say(`候補を ${state.candidates.length} 件取得（筆ポリゴン ${w.length} / OSM ${o.length}）`, 3500);
  goStep(3);
}

function startDraw() {
  state.drawing = { latlngs: [] };
  say('地図をタップして頂点を追加。終わったら「描き終わる」');
  render();
}

function finishDraw() {
  if (!state.drawing || state.drawing.latlngs.length < 3) { say('3点以上必要です'); return; }
  const latlngs = state.drawing.latlngs;
  const id = 'draw-' + Date.now();
  const c2 = centroid(latlngs);
  state.selected.set(id, {
    latlngs, source: '手描き', name: '', kind: '畑', ridge: '',
    area_m2: polygonAreaM2(latlngs), elev: null, _elevLat: c2.lat, _elevLng: c2.lng,
  });
  state.drawing = null;
  drawDrawLayer();
  drawCandidates();
  render();
}

function cancelDraw() { state.drawing = null; drawDrawLayer(); render(); }

map.on('click', e => {
  if (state.step === 1) { setBase(e.latlng.lat, e.latlng.lng); return; }
  if (state.drawing) {
    state.drawing.latlngs.push(e.latlng);
    drawDrawLayer();
  }
});

async function preview() {
  // 俯覧プレビュー: 拠点中心に表示。各区画の標高を取得して表に反映
  map.setView([state.base.lat, state.base.lng], Math.max(map.getZoom(), 15));
  for (const a of state.selected.values()) {
    if (a.elev === null) {
      a.elev = await fetchElevation(a._elevLat, a._elevLng);
      if (state.step === 7) render();
    }
  }
}

function finish() {
  goStep(8);
  say('セットアップ完了（試作なので保存はしません）', 4000);
  console.log('SETUP RESULT', JSON.stringify({
    base: state.base,
    areas: [...state.selected.values()].map(a => ({
      name: a.name, kind: a.kind, ridge: a.ridge, area_m2: Math.round(a.area_m2),
      elev: a.elev, latlngs: a.latlngs.map(p => [p.lat, p.lng]),
    })),
  }, null, 2));
}

function reset() {
  state.step = 0; state.base = null; state.candidates = [];
  state.selected.clear(); state.drawing = null;
  candLayer.clearLayers(); drawLayer.clearLayers();
  if (baseMarker) { baseMarker.remove(); baseMarker = null; }
  render();
}

render();
