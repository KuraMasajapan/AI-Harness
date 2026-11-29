// みはらし畑 形づくり試作 — 基本図形の組合せで田畑の形を作る
// データ: { areas: [{id, name, kind, ridge, pieces:[{type,x,y,w,h,rot}], area_m2}] }

const NS = 'http://www.w3.org/2000/svg';
const cv = document.getElementById('cv');
const state = {
  areas: [],
  activeArea: null,   // id
  sel: null,          // {areaId, pieceIdx}
};
let seq = 1;

const KIND_STYLE = {
  '田んぼ': { fill: '#7ec8e3', stroke: '#4a90a4' },
  '畑':     { fill: '#a98467', stroke: '#6c584c' },
  '竹やぶ': { fill: '#606c38', stroke: '#3a4520' },
  'その他': { fill: '#b5b5a8', stroke: '#77776a' },
};
const KINDS = Object.keys(KIND_STYLE);

// ---------- model ----------
function addArea() {
  const a = { id: 'a' + seq++, name: '', kind: '畑', ridge: '', area_m2: '', pieces: [] };
  state.areas.push(a);
  state.activeArea = a.id;
  renderPanel(); renderCanvas();
}

function getArea(id) { return state.areas.find(a => a.id === id); }

function addPiece(type) {
  let a = getArea(state.activeArea);
  if (!a) { addArea(); a = getArea(state.activeArea); }
  const base = { x: 500, y: 380, rot: 0 };
  const dims = { rect: [90, 70], tri: [90, 80], trap: [100, 70] }[type];
  a.pieces.push({ type, x: base.x, y: base.y, w: dims[0], h: dims[1], rot: 0 });
  state.sel = { areaId: a.id, pieceIdx: a.pieces.length - 1 };
  renderPanel(); renderCanvas();
}

function dupPiece() {
  const s = state.sel; if (!s) return;
  const a = getArea(s.areaId);
  const p = { ...a.pieces[s.pieceIdx], x: a.pieces[s.pieceIdx].x + 30, y: a.pieces[s.pieceIdx].y + 30 };
  a.pieces.push(p);
  state.sel = { areaId: a.id, pieceIdx: a.pieces.length - 1 };
  renderPanel(); renderCanvas();
}

function delPiece() {
  const s = state.sel; if (!s) return;
  getArea(s.areaId).pieces.splice(s.pieceIdx, 1);
  state.sel = null;
  renderPanel(); renderCanvas();
}

// ---------- geometry ----------
function shapePoints(p) {
  // local coords centered at 0,0
  const w = p.w / 2, h = p.h / 2;
  if (p.type === 'rect') return [[-w, -h], [w, -h], [w, h], [-w, h]];
  if (p.type === 'tri')  return [[0, -h], [w, h], [-w, h]];
  // trapezoid (上底短めの台形)
  return [[-w * .55, -h], [w * .55, -h], [w, h], [-w, h]];
}

function transform(p, pt) {
  const rad = p.rot * Math.PI / 180, c = Math.cos(rad), s = Math.sin(rad);
  return [p.x + pt[0] * c - pt[1] * s, p.y + pt[0] * s + pt[1] * c];
}

function pieceAreaPx(p) {
  if (p.type === 'rect') return p.w * p.h;
  if (p.type === 'tri')  return p.w * p.h / 2;
  return p.w * 0.55 * 2 * p.h / 2; // trapezoid approx
}

// ---------- rendering ----------
function renderCanvas() {
  cv.innerHTML = '';
  // 拠点の家
  const house = document.createElementNS(NS, 'g');
  house.innerHTML = `
    <rect x="470" y="330" width="60" height="45" fill="#8d6e63" stroke="#5d4037"/>
    <polygon points="465,330 535,330 500,300" fill="#a0522d" stroke="#5d4037"/>
    <text x="500" y="395" text-anchor="middle" font-size="13" fill="#4e342e">拠点（家）</text>`;
  cv.appendChild(house);

  for (const a of state.areas) {
    a.pieces.forEach((p, i) => {
      const pts = shapePoints(p).map(pt => transform(p, pt)).map(pt => pt.join(',')).join(' ');
      const st = KIND_STYLE[a.kind];
      const poly = document.createElementNS(NS, 'polygon');
      poly.setAttribute('points', pts);
      poly.setAttribute('fill', st.fill);
      poly.setAttribute('stroke', st.stroke);
      poly.setAttribute('fill-opacity', '0.85');
      const isSel = state.sel && state.sel.areaId === a.id && state.sel.pieceIdx === i;
      poly.setAttribute('class', 'piece' + (isSel ? ' sel' : ''));
      poly.dataset.area = a.id; poly.dataset.idx = i;
      cv.appendChild(poly);

      if (isSel) {
        // scale handle (bottom-right corner) & rotate handle (top-center)
        const br = transform(p, [p.w / 2 + 14, p.h / 2 + 14]);
        const th = transform(p, [0, -p.h / 2 - 24]);
        const mk = (cx, cy, cls, id) => {
          const c = document.createElementNS(NS, 'circle');
          c.setAttribute('cx', cx); c.setAttribute('cy', cy); c.setAttribute('r', 7);
          c.setAttribute('class', cls); c.dataset.hnd = id;
          cv.appendChild(c);
        };
        mk(br[0], br[1], 'hnd', 'scale');
        mk(th[0], th[1], 'rot', 'rot');
      }
    });
  }
}

function renderPanel() {
  const el = document.getElementById('areas');
  el.innerHTML = state.areas.map(a => `
    <div class="area ${a.id === state.activeArea ? 'active' : ''}" onclick="selectArea('${a.id}')">
      名前 <input type="text" value="${a.name}" placeholder="例: 上の田"
        onchange="updArea('${a.id}','name',this.value)" onclick="event.stopPropagation()">
      <select onchange="updArea('${a.id}','kind',this.value)" onclick="event.stopPropagation()">
        ${KINDS.map(k => `<option ${k === a.kind ? 'selected' : ''}>${k}</option>`).join('')}
      </select>
      畝 <input type="number" style="width:50px" value="${a.ridge}"
        onchange="updArea('${a.id}','ridge',this.value)" onclick="event.stopPropagation()">
      <button onclick="event.stopPropagation();delArea('${a.id}')">×</button>
      <div style="color:#888;margin-top:3px">形 ${a.pieces.length}個
        実面積 <input type="number" style="width:70px" value="${a.area_m2}" placeholder="㎡"
          onchange="updArea('${a.id}','area_m2',this.value)" onclick="event.stopPropagation()"></div>
    </div>`).join('') || '<div style="color:#999">まだ区画なし</div>';

  const s = state.sel;
  document.getElementById('pieceInfo').textContent = s
    ? `${s.pieceIdx + 1}番目の形（${getArea(s.areaId).name || '無名'}）` : 'なし';
}

function selectArea(id) { state.activeArea = id; renderPanel(); }
function updArea(id, k, v) { const a = getArea(id); if (a) a[k] = v; if (k === 'kind') renderCanvas(); }
function delArea(id) {
  state.areas = state.areas.filter(a => a.id !== id);
  if (state.activeArea === id) state.activeArea = state.areas[0]?.id ?? null;
  if (state.sel?.areaId === id) state.sel = null;
  renderPanel(); renderCanvas();
}

// ---------- pointer interaction ----------
let drag = null;

function svgPt(e) {
  const pt = cv.createSVGPoint();
  pt.x = e.clientX; pt.y = e.clientY;
  return pt.matrixTransform(cv.getScreenCTM().inverse());
}

cv.addEventListener('pointerdown', e => {
  const p = svgPt(e);
  const hnd = e.target.dataset?.hnd;
  if (hnd && state.sel) {
    const piece = getArea(state.sel.areaId).pieces[state.sel.pieceIdx];
    drag = { mode: hnd, piece, sx: p.x, sy: p.y,
      w0: piece.w, h0: piece.h, rot0: piece.rot, cx: piece.x, cy: piece.y };
    e.preventDefault(); return;
  }
  const t = e.target.closest?.('.piece');
  if (t) {
    state.sel = { areaId: t.dataset.area, pieceIdx: +t.dataset.idx };
    state.activeArea = t.dataset.area;
    const piece = getArea(t.dataset.area).pieces[+t.dataset.idx];
    drag = { mode: 'move', piece, sx: p.x, sy: p.y, x0: piece.x, y0: piece.y };
    renderPanel(); renderCanvas();
    e.preventDefault(); return;
  }
  state.sel = null; renderPanel(); renderCanvas();
});

cv.addEventListener('pointermove', e => {
  if (!drag) return;
  const p = svgPt(e);
  if (drag.mode === 'move') {
    drag.piece.x = drag.x0 + p.x - drag.sx;
    drag.piece.y = drag.y0 + p.y - drag.sy;
  } else if (drag.mode === 'scale') {
    // 形中心からの距離比で拡縮
    const d0 = Math.hypot(drag.sx - drag.cx, drag.sy - drag.cy) || 1;
    const d1 = Math.hypot(p.x - drag.cx, p.y - drag.cy) || 1;
    drag.piece.w = Math.max(15, drag.w0 * d1 / d0);
    drag.piece.h = Math.max(15, drag.h0 * d1 / d0);
  } else if (drag.mode === 'rot') {
    const a0 = Math.atan2(drag.sy - drag.cy, drag.sx - drag.cx);
    const a1 = Math.atan2(p.y - drag.cy, p.x - drag.cx);
    drag.piece.rot = ((drag.rot0 + (a1 - a0) * 180 / Math.PI) % 360 + 360) % 360;
  }
  renderCanvas();
});

window.addEventListener('pointerup', () => drag = null);

// ---------- output ----------
function finish() {
  const out = {
    base: { name: '拠点（家）' },
    areas: state.areas.map(a => ({
      name: a.name || '(無名)', kind: a.kind, ridge: a.ridge,
      area_m2: a.area_m2 || null,
      pieces: a.pieces.map(p => ({ type: p.type,
        x: Math.round(p.x), y: Math.round(p.y),
        w: Math.round(p.w), h: Math.round(p.h), rot: Math.round(p.rot) })),
    })),
  };
  console.log('COMPOSE RESULT', JSON.stringify(out, null, 2));
  alert(`区画 ${state.areas.length}件を登録（コンソールにJSON出力）`);
}

// demo: 最初に1区画だけ作っておく
addArea();
