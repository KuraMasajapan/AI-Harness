// みはらし畑 3D形づくり試作 — 基本図形を薄直方体として配置、地形に高低差
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { TransformControls } from 'three/addons/controls/TransformControls.js';

const W = 1000, D = 700;         // キャンバス基準サイズ (px相当 → 1単位=1px)
const THICK = 4;                 // 区画プリズムの厚さ

const state = { areas: [], activeArea: null, sel: null, terrain: 'hill' };
let seq = 1;

const KIND_COLOR = {
  '田んぼ': 0x7ec8e3, '畑': 0xa98467, '竹やぶ': 0x606c38, 'その他': 0xb5b5a8,
};
const KINDS = Object.keys(KIND_COLOR);

// ---------- terrain ----------
function terrainH(x, z) {
  if (state.terrain === 'flat') return 0;
  // 山間部をイメージした滑らかな起伏（南東が谷側）
  return 18 * Math.sin(x / 260) * Math.cos(z / 220)
       + 10 * Math.sin((x + z) / 170)
       + 0.02 * (x + z);
}

// ---------- three.js ----------
const view = document.getElementById('view');
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(devicePixelRatio);
view.appendChild(renderer.domElement);
function fit() {
  const w = view.clientWidth || window.innerWidth - 300;
  const h = view.clientHeight || window.innerHeight;
  renderer.setSize(w, h);
  if (camera) { camera.aspect = w / h; camera.updateProjectionMatrix(); }
}
window.addEventListener('resize', fit);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xdfe8d5);
scene.fog = new THREE.Fog(0xdfe8d5, 1500, 3200);

const camera = new THREE.PerspectiveCamera(45, view.clientWidth / view.clientHeight, 1, 8000);
camera.position.set(0, 420, 620);

const orbit = new OrbitControls(camera, renderer.domElement);
orbit.target.set(0, 0, 60);
orbit.maxPolarAngle = Math.PI * 0.49;

scene.add(new THREE.AmbientLight(0xffffff, 0.75));
const sun = new THREE.DirectionalLight(0xffffff, 1.1);
sun.position.set(300, 500, 200);
scene.add(sun);

// 地面
let ground = null;
function buildGround() {
  if (ground) { scene.remove(ground); ground.geometry.dispose(); }
  const seg = 80;
  const g = new THREE.PlaneGeometry(W * 1.6, D * 1.6, seg, seg);
  g.rotateX(-Math.PI / 2);
  const pos = g.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    pos.setY(i, terrainH(pos.getX(i), pos.getZ(i)));
  }
  g.computeVertexNormals();
  ground = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color: 0xcbc39a }));
  scene.add(ground);
}
buildGround();

// 拠点の家
const house = new THREE.Group();
{
  const base = new THREE.Mesh(new THREE.BoxGeometry(60, 40, 45),
    new THREE.MeshLambertMaterial({ color: 0x8d6e63 }));
  base.position.y = 20;
  const roof = new THREE.Mesh(new THREE.ConeGeometry(45, 30, 4),
    new THREE.MeshLambertMaterial({ color: 0xa0522d }));
  roof.position.y = 55; roof.rotation.y = Math.PI / 4;
  house.add(base, roof);
}
scene.add(house);

// ---------- pieces ----------
const piecesGroup = new THREE.Group();
scene.add(piecesGroup);

function footprint(type, w, h) {
  const s = new THREE.Shape();
  const hw = w / 2, hh = h / 2;
  const pts = type === 'rect' ? [[-hw, -hh], [hw, -hh], [hw, hh], [-hw, hh]]
    : type === 'tri' ? [[0, -hh], [hw, hh], [-hw, hh]]
    : [[-hw * .55, -hh], [hw * .55, -hh], [hw, hh], [-hw, hh]]; // trap
  s.moveTo(pts[0][0], pts[0][1]);
  pts.slice(1).forEach(p => s.lineTo(p[0], p[1]));
  s.closePath();
  return s;
}

function makeMesh(p, kind) {
  const geo = new THREE.ExtrudeGeometry(footprint(p.type, p.w, p.h),
    { depth: THICK, bevelEnabled: false });
  geo.rotateX(-Math.PI / 2); // footprint → XZ平面、厚さはY方向
  const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color: KIND_COLOR[kind] }));
  return m;
}

function addArea() {
  const a = { id: 'a' + seq++, name: '', kind: '畑', ridge: '', area_m2: '', pieces: [] };
  state.areas.push(a);
  state.activeArea = a.id;
  renderPanel();
}

const getArea = id => state.areas.find(a => a.id === id);

function addPiece(type) {
  let a = getArea(state.activeArea);
  if (!a) { addArea(); a = getArea(state.activeArea); }
  const dims = { rect: [90, 70], tri: [90, 80], trap: [100, 70] }[type];
  const piece = { type, w: dims[0], h: dims[1], mesh: null };
  a.pieces.push(piece);
  placePiece(a, piece, 120, 120);
  state.sel = { areaId: a.id, piece };
  attachControl(piece.mesh);
  renderPanel();
}

function placePiece(a, piece, x, z) {
  if (piece.mesh) piecesGroup.remove(piece.mesh);
  piece.mesh = makeMesh(piece, a.kind);
  piece.mesh.position.set(x, terrainH(x, z), z);
  piece.mesh.userData.areaId = a.id;
  piece.mesh.userData.piece = piece;
  piecesGroup.add(piece.mesh);
}

function snapToTerrain(mesh) {
  mesh.position.y = terrainH(mesh.position.x, mesh.position.z);
}

function dupPiece() {
  if (!state.sel) return;
  const a = getArea(state.sel.areaId);
  const s = state.sel.piece;
  const np = { ...s, mesh: null };
  a.pieces.push(np);
  placePiece(a, np, s.mesh.position.x + 40, s.mesh.position.z + 40);
  state.sel = { areaId: a.id, piece: np };
  attachControl(np.mesh);
  renderPanel();
}

function delPiece() {
  if (!state.sel) return;
  const a = getArea(state.sel.areaId);
  a.pieces = a.pieces.filter(p => p !== state.sel.piece);
  piecesGroup.remove(state.sel.piece.mesh);
  state.sel = null;
  ctrl.detach();
  renderPanel();
}

// ---------- transform controls ----------
const ctrl = new TransformControls(camera, renderer.domElement);
ctrl.addEventListener('dragging-changed', e => orbit.enabled = !e.value);
ctrl.addEventListener('objectChange', () => {
  // 回転はY軸、拡縮はX/Zのみに効くよう握る
  snapToTerrain(ctrl.object);
});
scene.add(ctrl);

function setMode(m) { ctrl.setMode(m); }
function attachControl(mesh) {
  ctrl.attach(mesh);
  // scale モード時の押し出し方向の暴走を防ぐためuniform推奨、rotateはYのみ
  ctrl.showX = ctrl.showZ = true;
}
setMode('translate');

// クリックで選択
const ray = new THREE.Raycaster();
const mouse = new THREE.Vector2();
renderer.domElement.addEventListener('pointerdown', e => {
  mouse.x = (e.offsetX / view.clientWidth) * 2 - 1;
  mouse.y = -(e.offsetY / view.clientHeight) * 2 + 1;
  ray.setFromCamera(mouse, camera);
  const hit = ray.intersectObjects(piecesGroup.children, false)[0];
  if (hit) {
    state.sel = { areaId: hit.object.userData.areaId, piece: hit.object.userData.piece };
    state.activeArea = hit.object.userData.areaId;
    attachControl(hit.object);
  } else {
    state.sel = null;
    ctrl.detach();
  }
  renderPanel();
});

// ---------- panel ----------
function renderPanel() {
  const el = document.getElementById('areas');
  el.innerHTML = state.areas.map(a => `
    <div class="area ${a.id === state.activeArea ? 'active' : ''}" onclick="selectArea('${a.id}')">
      名前 <input type="text" value="${a.name}" placeholder="例: 上の田"
        onchange="updArea('${a.id}','name',this.value)" onclick="event.stopPropagation()">
      <select onchange="updArea('${a.id}','kind',this.value)" onclick="event.stopPropagation()">
        ${KINDS.map(k => `<option ${k === a.kind ? 'selected' : ''}>${k}</option>`).join('')}
      </select>
      畝 <input type="number" style="width:46px" value="${a.ridge}"
        onchange="updArea('${a.id}','ridge',this.value)" onclick="event.stopPropagation()">
      <button onclick="event.stopPropagation();delArea('${a.id}')">×</button>
      <div style="color:#888;margin-top:3px">形 ${a.pieces.length}個
        標高 ~${a.pieces.length ? Math.round(a.pieces[0].mesh?.position.y ?? 0) : 0}m
        実面積 <input type="number" style="width:64px" value="${a.area_m2}" placeholder="㎡"
          onchange="updArea('${a.id}','area_m2',this.value)" onclick="event.stopPropagation()"></div>
    </div>`).join('') || '<div style="color:#999">まだ区画なし</div>';
  const s = state.sel;
  document.getElementById('pieceInfo').textContent = s
    ? `${getArea(s.areaId).name || '無名'} の形（標高 ${Math.round(s.piece.mesh.position.y)}）` : 'なし';
}

function selectArea(id) { state.activeArea = id; renderPanel(); }
function updArea(id, k, v) {
  const a = getArea(id); if (!a) return;
  a[k] = v;
  if (k === 'kind') a.pieces.forEach(p => { p.mesh.material.color.setHex(KIND_COLOR[a.kind]); });
}
function delArea(id) {
  const a = getArea(id); if (!a) return;
  a.pieces.forEach(p => piecesGroup.remove(p.mesh));
  state.areas = state.areas.filter(x => x.id !== id);
  if (state.activeArea === id) state.activeArea = state.areas[0]?.id ?? null;
  if (state.sel?.areaId === id) { state.sel = null; ctrl.detach(); }
  renderPanel();
}

// ---------- terrain switch ----------
function setTerrain(t) {
  state.terrain = t;
  buildGround();
  piecesGroup.children.forEach(snapToTerrain);
  renderPanel();
}

// ---------- output ----------
function finish() {
  const out = {
    terrain: state.terrain,
    areas: state.areas.map(a => ({
      name: a.name || '(無名)', kind: a.kind, ridge: a.ridge,
      area_m2: a.area_m2 || null,
      pieces: a.pieces.map(p => ({ type: p.type,
        x: Math.round(p.mesh.position.x), z: Math.round(p.mesh.position.z),
        elev: Math.round(p.mesh.position.y),
        w: Math.round(p.w * p.mesh.scale.x), h: Math.round(p.h * p.mesh.scale.z),
        rotY: Math.round(p.mesh.rotation.y * 180 / Math.PI) })),
    })),
  };
  console.log('COMPOSE3D RESULT', JSON.stringify(out, null, 2));
  alert(`区画 ${state.areas.length}件を登録（コンソールにJSON出力）`);
}

// window scope for inline handlers
Object.assign(window, { addArea, addPiece, selectArea, updArea, delArea, setMode, dupPiece, delPiece, setTerrain, finish });

// init
addArea();
fit();
(function loop() { requestAnimationFrame(loop); fit(); orbit.update(); renderer.render(scene, camera); })();
