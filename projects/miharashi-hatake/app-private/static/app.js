const $=id=>document.getElementById(id);
// theme (light/dark, persisted)
const THEME=localStorage.getItem('theme')||'light';
document.documentElement.dataset.theme=THEME;
const paintThemeBtn=()=>{const b=$('theme-toggle');if(b)b.textContent=document.documentElement.dataset.theme==='dark'?'🌙':'☀️'};
const api=async(p,o)=>{const r=await fetch('/api/'+p,o?{method:o.method||'POST',headers:{'Content-Type':'application/json'},body:o.body?JSON.stringify(o.body):undefined,cache:'no-store'}:{cache:'no-store'});if(r.status===401&&p!=='me'){showLogin();throw new Error('ログインが必要です')}if(!r.ok)throw new Error((await r.json().catch(()=>({}))).detail||r.status);return r.json()};
const KIND_LABEL={tanbo:'田んぼ',hatake:'畑',takeyabu:'竹やぶ',other:'その他'};
const PRESETS_BY_KIND={tanbo:['水管理','除草','その他'],hatake:['水やり','除草','その他'],takeyabu:['草刈り','その他'],other:['その他']};
const PRESETS=r=>PRESETS_BY_KIND[r?.kind]||['その他'];
const WORK_TYPES=['植付け','圃場整備','水管理','水やり','除草','施肥','防除','収穫','草刈り','その他'];
let S={maps:[],regions:[],crops:[],logs:[],members:[],equipment:[],maintenance:[],mapId:1,sel:null,zoom:100,editLog:null,drawing:false,verts:[],imgTok:0,vis:null,polyEdit:null,drag:null};
const PALETTE=['#66682a','#17629c','#b85b08','#725391','#14724a','#805538','#a92e52','#177c8b','#688309','#505b64','#75435f','#3b6592','#855b12','#4e764f'];
const regionColor=r=>PALETTE[S.regions.indexOf(r)%PALETTE.length];
const rgba=(hex,a)=>{const n=parseInt(hex.slice(1),16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`};
const today=()=>new Date().toLocaleDateString('sv');
const regionNo=r=>String(S.regions.indexOf(r)+1).padStart(2,'0');
const regionCrops=rid=>S.crops.filter(c=>c.region_id===rid);
const activeCrops=rid=>regionCrops(rid).filter(c=>!c.ended);
const isFallow=r=>regionCrops(r.id).length>0&&activeCrops(r.id).length===0;
const stateOf=r=>activeCrops(r.id).length?'作付け中':(regionCrops(r.id).length?'休閑中':'未作付け');
const cropNames=r=>activeCrops(r.id).map(c=>c.name).join('・')||'—';
function fmt(d){if(!d)return'';const t=new Date(d+'T00:00:00'),now=new Date(today()+'T00:00:00'),diff=Math.round((now-t)/864e5);return diff===0?'今日':diff===1?'昨日':d.slice(5).replace('-','/')}
async function load(){const[m,rg,c,l,mb,eq,mt]=await Promise.all([api('maps'),api('regions'),api('crops'),api('work-logs'),api('members'),api('equipment'),api('maintenance-logs')]);Object.assign(S,{maps:m,regions:rg,crops:c,logs:l,members:mb,equipment:eq,maintenance:mt});
  if(!S.regions.some(r=>r.id===S.sel))S.sel=S.regions[0]?.id??null;}
function kindSel(el,any){el.innerHTML=(any?'<option value="">すべての種類</option>':'')+Object.entries(KIND_LABEL).map(([k,v])=>`<option value="${k}">${v}</option>`).join('')}
function feedback(el,msg,err){el.textContent=msg;el.dataset.error=err?'true':'false';if(!err)setTimeout(()=>{if(el.textContent===msg)el.textContent=''},4000)}
// ---------- map ----------
function currentMap(){return S.maps.find(m=>m.id===S.mapId)||S.maps[0]}
function buildMap(){const w=$('map-world');w.innerHTML='';const mp=currentMap();if(!mp)return;
  const img=new Image();img.src=/^https?:/.test(mp.image)?mp.image:'/'+mp.image;img.alt=mp.name;
  img.onload=()=>{const ar=img.naturalWidth/img.naturalHeight;w.style.aspectRatio=String(ar);
    w.appendChild(img);
    const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
    svg.setAttribute('viewBox',`0 0 ${img.naturalWidth} ${img.naturalHeight}`);
    svg.style.cssText='position:absolute;inset:0;width:100%;height:100%';
    w.appendChild(svg);
    S.regions.filter(r=>r.map_id===mp.id&&(!S.vis||S.vis.has(r.id))).forEach(r=>{
      const p=document.createElementNS('http://www.w3.org/2000/svg','polygon');
      p.setAttribute('points',r.polygon.map(pt=>pt.join(',')).join(' '));
      const hl=S.sel===r.id,col=regionColor(r);
      p.setAttribute('fill',hl?'rgba(255,243,172,.4)':rgba(col,.22));
      p.setAttribute('stroke',hl?'#fff3ac':col);p.setAttribute('stroke-width',hl?'7':'3.4');
      p.setAttribute('vector-effect','non-scaling-stroke');
      if(hl)p.classList.add('parcel-glow');
      p.style.cursor='pointer';p.onclick=e=>{e.stopPropagation();S.sel=r.id;renderSel();buildMap();renderLists()}
      svg.appendChild(p);
      const cx=r.polygon.reduce((a,pt)=>a+pt[0],0)/r.polygon.length,cy=r.polygon.reduce((a,pt)=>a+pt[1],0)/r.polygon.length;
      const lb=document.createElement('button');lb.className='map-label';lb.dataset.kind=KIND_LABEL[r.kind]||'その他';
      lb.style.left=(cx/img.naturalWidth*100)+'%';lb.style.top=(cy/img.naturalHeight*100)+'%';
      lb.setAttribute('aria-pressed',hl?'true':'false');lb.innerHTML=`<span class="number">${regionNo(r)}</span> <span class="pin-name">${r.name}</span>`;
      lb.onclick=()=>{S.sel=r.id;renderSel();buildMap();renderLists()};w.appendChild(lb);});
    if(S.polyEdit)drawEditOverlay(svg);
    // 拠点ラベル(地図の北側中央に固定表示)
    if(mp.id===1){const hb=document.createElement('button');hb.className='map-label';hb.dataset.kind='拠点';hb.style.left='50%';hb.style.top='9%';hb.innerHTML='⌂ 機具台帳';hb.onclick=()=>location.hash='#equipment';w.appendChild(hb)}
  };
  img.onerror=()=>{$('map-error').hidden=false};
}
function applyZoom(){$('map-world').style.width=S.zoom+'%';$('zoom-value').textContent=`表示倍率 ${S.zoom}%`}
// ---------- lists ----------
function rowFor(r,goto){const li=document.createElement('li');li.dataset.kind=KIND_LABEL[r.kind]||'その他';
  const a=document.createElement('a');a.className='area-row';a.href=goto?'#detail':'#';a.setAttribute('aria-pressed',S.sel===r.id?'true':'false');
  a.innerHTML=`<span class="number" style="border-color:${regionColor(r)};color:${regionColor(r)}">${regionNo(r)}</span><span class="area-name"><b>${r.name}</b><small>${KIND_LABEL[r.kind]||r.kind}${r.ridge_count?' · 畝'+r.ridge_count+'本':''} · ${stateOf(r)==='未作付け'?'—':stateOf(r)==='休閑中'?'休閑中':cropNames(r)}</small></span><span class="selected-word">選択中</span>${goto?'<span aria-hidden="true">›</span>':''}`;
  a.onclick=goto?e=>{e.preventDefault();select(r.id)}:e=>{e.preventDefault();S.sel=r.id;renderSel();buildMap();renderLists()};li.appendChild(a);return li}
function filtered(q,k){const qs=q.toLowerCase().replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65296)).split(/\s+/).filter(Boolean);return S.regions.filter(r=>(!k||r.kind===k)&&(!q||qs.every(w=>(r.name+regionNo(r)+regionCrops(r.id).map(c=>c.name).join(' ')+(KIND_LABEL[r.kind]||'')).toLowerCase().includes(w))))}
function renderLists(){const q1=$('home-search').value.trim(),k1=$('home-kind').value,f1=filtered(q1,k1);
  $('home-list').innerHTML='';f1.forEach(r=>$('home-list').appendChild(rowFor(r,false)));
  $('home-count').textContent=`${f1.length} / ${S.regions.length} 区画`;
  const q2=$('areas-search').value.trim(),k2=$('areas-kind').value,f2=filtered(q2,k2);
  $('areas-list').innerHTML='';f2.forEach(r=>$('areas-list').appendChild(rowFor(r,true)));
  $('areas-count').textContent=`${f2.length} 区画が見つかりました`}
function select(id){S.sel=id;const r=S.regions.find(x=>x.id===id);if(r&&r.map_id!==S.mapId){S.mapId=r.map_id;refreshMapSelect()}renderAll();location.hash='#detail/'+id}
function pick(id){select(id)}
// ---------- quick record ----------
const qlBusy=new Set();
async function quickLog(rid,type,fb){if(qlBusy.has(rid+type))return;qlBusy.add(rid+type);try{await api('work-logs',{body:{date:today(),region_id:rid,work_type:type,author:S.person}});
  try{S.logs=await api('work-logs');renderRecent()}catch{}
  feedback(fb,`${type}を記録しました`);
  if($('detail')&&!$('detail').hidden)renderDetail()}catch(e){feedback(fb,'保存できませんでした: '+e.message,1)}qlBusy.delete(rid+type)}
function presetBar(el,rid,fb){el.innerHTML='';const r=S.regions.find(x=>x.id===rid);PRESETS(r).forEach(t=>{const b=document.createElement('button');b.type='button';b.textContent=t+'を記録';b.onclick=async()=>{const o=b.textContent;b.disabled=true;b.textContent='保存中…';try{await quickLog(rid,t,fb)}finally{b.disabled=false;b.textContent=o}};el.appendChild(b)})}
const STATUS_LABEL={new:'確認待ち',rejected:'差し戻し',question:'回答待ち'};
function statusPill(st){return st&&st!=='ok'?` <span class="pill status-${st}">${STATUS_LABEL[st]||st}</span>`:''}
function logLine(l){const r=S.regions.find(x=>x.id===l.region_id);const cc=S.crops.find(x=>x.id===l.crop_id);const crop=cc?`／${cc.name}`:'';return `<span class="meta">${fmt(l.date)} · 入力者 ${l.author||'—'}${l.updated_by&&l.updated_by!==l.author?` (訂正 ${l.updated_by})`:''}</span>${statusPill(l.status)}<br><b>${l.work_type}</b>${l.amount?` ${l.amount}${l.unit||''}`:''} <span class="meta">${r?r.name:'?'}${crop}</span>${l.memo?'<br>'+l.memo:''}`}
function renderRecent(){$('recent').innerHTML='';const ls=S.logs.slice(0,3);
  if(!ls.length){$('recent').innerHTML='<li class="meta">記録はまだありません</li>';return}
  ls.forEach(l=>{const li=document.createElement('li');
  li.innerHTML=logLine(l)+` <a href="#detail">区画へ</a> <a href="#work">訂正</a>`;
  const as=li.querySelectorAll('a');as[0].onclick=e=>{e.preventDefault();select(l.region_id)};as[1].onclick=()=>{S.editLog=l};$('recent').appendChild(li)})}
function renderSel(){const r=S.regions.find(x=>x.id===S.sel);
  $('selected-name').textContent=r?`${regionNo(r)} ${r.name}`:'区画を選んでください';
  $('selected-meta').textContent=r?`${KIND_LABEL[r.kind]||r.kind}${r.ridge_count?' · 畝'+r.ridge_count:''} · ${isFallow(r)?'休閑中':cropNames(r)}`:'';
  $('map-selection').textContent=r?`選択中: ${r.name}`:'';
  if(r)presetBar($('home-presets'),r.id,$('home-feedback'))}
// ---------- detail ----------
function renderDetail(){const r=S.regions.find(x=>x.id===S.sel);if(!r)return;
  $('detail-title').textContent=`${regionNo(r)} ${r.name}`;
  const st=stateOf(r);$('detail-state').textContent=st;$('detail-state').className='pill'+(st==='休閑中'?' fallow':'');
  const lastWater=S.logs.find(l=>l.region_id===r.id&&l.work_type==='水管理');
  $('facts').innerHTML=[['種類',KIND_LABEL[r.kind]||r.kind],['畝',r.ridge_count?r.ridge_count+'本':'—'],['面積',r.area_m2?r.area_m2+' m²':'—'],['状態',stateOf(r)],['水管理',lastWater?`${fmt(lastWater.date)} 実施`:'記録なし'],['地図',(S.maps.find(m=>m.id===r.map_id)||{}).name||'—'],['区画メモ',r.memo||'—']].map(([k,v])=>`<div><dt class="meta">${k}</dt><dd><b>${v}</b></dd></div>`).join('');
  const ac=activeCrops(r.id),ec=regionCrops(r.id).filter(c=>c.ended);
  $('plant-active').innerHTML=ac.length?ac.map(c=>`<li><b>${c.name}</b><br><span class="meta">${c.author?'入力者 '+c.author+' · ':''}植付け ${c.planted_on||'—'}${c.expected_harvest_note?' · '+c.expected_harvest_note:''}</span><br><button type="button" data-end="${c.id}">この作付けを終了</button></li>`).join(''):'<li class="meta">作付けなし</li>';
  $('plant-ended').innerHTML=ec.map(c=>`<li>${c.name} <span class="meta">（${c.planted_on||'—'}〜${c.ended_on||'—'}）</span></li>`).join('')||'<li class="meta">なし</li>';
  document.querySelectorAll('[data-end]').forEach(b=>b.onclick=async()=>{if(!confirm('この作付けを終了しますか？'))return;await api(`crops/${b.dataset.end}`,{method:'PUT',body:{ended:1,ended_on:today(),ended_by:S.person}});S.crops=await api('crops');renderDetail();renderLists();renderSel()});
  presetBar($('detail-presets'),r.id,$('detail-feedback'));
  const logs=S.logs.filter(l=>l.region_id===r.id);
  $('detail-logs').innerHTML=logs.length?logs.map(l=>`<li>${logLine(l)} <button type="button" data-edit="${l.id}">訂正</button></li>`).join(''):'<li class="meta">記録はまだありません</li>';
  document.querySelectorAll('[data-edit]').forEach(b=>b.onclick=()=>{S.editLog=S.logs.find(l=>l.id==b.dataset.edit);location.hash='#work'})}
// ---------- work form ----------
function renderWorkForm(){const f=$('work-form');const e=S.editLog;
  $('work-author').textContent=e?`記録者: ${e.author||'—'} の記録を訂正中`:`入力者: ${S.person||'—'}（右上で切り替えられます）`;
  f.date.value=e?e.date:today();
  f.area.innerHTML=S.regions.map(r=>`<option value="${r.id}" ${(e?e.region_id===r.id:S.sel===r.id)?'selected':''}>${regionNo(r)} ${r.name}</option>`).join('');
  f.area.disabled=false;const selRid=+(e?e.region_id:(f.area.value||S.sel))||S.sel;
  const crops=regionCrops(selRid);
  f.crop.innerHTML='<option value="">（作付けと結びつけない）</option>'+crops.map(c=>`<option value="${c.id}" ${e&&e.crop_id===c.id?'selected':''}>${c.name}${c.ended?'（終了済み）':''}</option>`).join('');
  f.crop.onchange=null;
  const selRegion=S.regions.find(x=>x.id===selRid);
  const defType=e?e.work_type:(PRESETS(selRegion)[0]||'その他');
  $('work-types').innerHTML=WORK_TYPES.map(t=>`<label><input type="radio" name="wtype" value="${t}" ${defType===t?'checked':''}>${t}</label>`).join('');
  const syncH=()=>{const isH=document.querySelector('[name=wtype]:checked')?.value==='収穫';$('harvest-fields').hidden=!isH;f.crop.required=isH;f.amount.required=isH;f.amount.disabled=!isH;f.unit.disabled=!isH;if(!isH){f.amount.value=''}}
  document.querySelectorAll('[name=wtype]').forEach(r=>r.onchange=syncH);syncH();
  $('harvest-fields').hidden=defType!=='収穫';
  $('work-back').href=S.backTo||'#home';$('work-back').onclick=()=>{S.editLog=null};
  $('work-title').textContent=e?'作業を訂正':'作業を記録';
  if(e&&e.crop_id){let o=[...f.crop.options].find(o=>+o.value===e.crop_id);if(!o){o=new Option('（終了済みの作付け）',e.crop_id);f.crop.add(o)}f.crop.value=e.crop_id}
  f.amount.value=e?.amount||'';f.unit.value=e?.unit||'kg';
  f.amount.required=defType==='収穫';f.memo.value=e?.memo||'';$('work-delete').hidden=!e;
  $('work-save').textContent=e?'訂正を保存する':'保存する';$('work-feedback').textContent=''}
fAreaChange=()=>{const f=$('work-form');const crops=regionCrops(+f.area.value);f.crop.innerHTML='<option value="">（作付けと結びつけない）</option>'+crops.map(c=>`<option value="${c.id}">${c.name}${c.ended?'（終了済み）':''}</option>`).join('')};
let nudgeMeta=null;
window.nudge=(dx,dy)=>{const rid=+($('preview').dataset.selRegion||0);if(!rid||!nudgeMeta)return;
  const r=S.regions.find(x=>x.id===rid);const k=Math.round(10*nudgeMeta.scale);r.polygon=r.polygon.map(pt=>[pt[0]+dx*k,pt[1]+dy*k]);
  const ps=nudgeMeta.svg.querySelectorAll('polygon');const regs=[...new Set(S.regions.filter(x=>x.map_id===1).map(x=>x.id))];const idx=regs.indexOf(rid);if(ps[idx])ps[idx].setAttribute('points',r.polygon.map(pt=>pt.join(',')).join(' '));
  const tx=nudgeMeta.svg.querySelectorAll('text')[idx];if(tx){const cx=r.polygon.reduce((a,pt)=>a+pt[0],0)/r.polygon.length,cy=r.polygon.reduce((a,pt)=>a+pt[1],0)/r.polygon.length;tx.setAttribute('x',cx);tx.setAttribute('y',cy)}
  const ck=$('image-check');if(ck){ck.checked=false;$('image-apply').disabled=true}};
let saving=false;
async function saveWork(ev){ev.preventDefault();if(saving)return;const f=$('work-form');const type=document.querySelector('[name=wtype]:checked')?.value;
  if(!type)return feedback($('work-feedback'),'作業の種類を選んでください',1);
  const e=S.editLog;
  const body={date:f.date.value,region_id:+f.area.value,crop_id:f.crop.value?+f.crop.value:null,work_type:type,memo:f.memo.value||null,author:e?e.author:S.person,updated_by:e?S.person:null,
    amount:type==='収穫'&&f.amount.value?+f.amount.value:null,unit:type==='収穫'?f.unit.value:null};
  saving=true;$('work-save').disabled=true;
  let wrote=false;
  try{
    if(e)await api('work-logs/'+e.id,{method:'PUT',body});else await api('work-logs',{body});
    wrote=true;
    try{S.logs=await api('work-logs');renderRecent()}catch{}
    if(e){S.editLog=S.logs.find(l=>l.id===e.id)||null;renderWorkForm()}
    else{S.editLog=null;f.reset();f.date.value=today();renderWorkForm()}
    saving=false;$('work-save').disabled=false;feedback($('work-feedback'),'保存しました')}
  catch(e2){feedback($('work-feedback'),'保存できませんでした: '+e2.message,1);saving=false;$('work-save').disabled=false}
  /* unlocked in route() */}
// ---------- draw mode ----------
function toggleDraw(){S.drawing=!S.drawing;S.verts=[];$('draw-toggle').setAttribute('aria-pressed',S.drawing);
  $('draw-hint').textContent=S.drawing?'地図上をクリックして頂点を打ち、ダブルクリックで確定します':'地図と一覧の番号は同じ区画を示します。家・納屋からは機具台帳を開けます。'}
function svgClick(ev){if(!S.drawing)return;const svg=ev.currentTarget,rct=svg.getBoundingClientRect();
  const x=(ev.clientX-rct.left)/rct.width*svg.viewBox.baseVal.width,y=(ev.clientY-rct.top)/rct.height*svg.viewBox.baseVal.height;
  S.verts.push([x,y]);
  const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',10);c.setAttribute('fill','#d9a441');svg.appendChild(c);
  if(S.verts.length>2){const p=document.createElementNS('http://www.w3.org/2000/svg','polygon');p.setAttribute('points',S.verts.map(pt=>pt.join(',')).join(' '));p.setAttribute('fill','rgba(255,225,122,.3)');p.setAttribute('stroke','#d9a441');p.setAttribute('stroke-width','3');svg.appendChild(p)}}
async function svgDbl(ev){if(!S.drawing||S.verts.length<3)return;ev.preventDefault();
  const name=prompt('区画名');if(!name){S.verts=[];toggleDraw();return}
  const kind=prompt('種類（tanbo/hatake/takeyabu）','hatake')||'hatake';
  const ridge=parseInt(prompt('畝の数（任意）')||'')||null;
  try{await api('regions',{body:{map_id:S.mapId,name,kind,ridge_count:ridge,polygon:S.verts}});
    S.regions=await api('regions');toggleDraw();renderAll()}catch(e){alert('保存できませんでした: '+e.message)}}
// ---------- visibility filter ----------
function renderVisList(){const el=$('vis-list');if(!el)return;
  el.innerHTML='';
  S.regions.filter(r=>r.map_id===S.mapId).forEach(r=>{
    const lb=document.createElement('label');lb.className='check vis-check';
    const cb=document.createElement('input');cb.type='checkbox';
    const vis=!S.vis||S.vis.has(r.id);cb.checked=vis;
    cb.onchange=()=>{if(!S.vis)S.vis=new Set(S.regions.map(x=>x.id));cb.checked?S.vis.add(r.id):S.vis.delete(r.id);buildMap()};
    const sw=document.createElement('span');sw.className='vis-sw';sw.style.borderColor=regionColor(r);sw.textContent=regionNo(r);
    lb.append(cb,sw,document.createTextNode(r.name));el.appendChild(lb)})}
// ---------- polygon edit mode ----------
function startPolyEdit(){const r=S.regions.find(x=>x.id===S.sel);
  if(!r){feedback($('home-feedback'),'先に区画を選んでください',1);return}
  S.polyEdit={rid:r.id,verts:r.polygon.map(p=>[...p]),vi:-1};
  if(S.drawing)toggleDraw();
  $('poly-edit-bar').hidden=false;
  $('poly-edit-toggle').setAttribute('aria-pressed','true');
  $('draw-hint').textContent=`${r.name}の形を編集中。●をドラッグして調整、確定で保存`;
  buildMap()}
function endPolyEdit(){S.polyEdit=null;S.drag=null;$('poly-edit-bar').hidden=true;
  $('poly-edit-toggle').setAttribute('aria-pressed','false');
  $('draw-hint').textContent='地図と一覧の番号は同じ区画を示します。家・納屋からは機具台帳を開けます。';
  buildMap()}
async function savePolyEdit(){const e=S.polyEdit;if(!e||e.verts.length<3)return;
  const r=S.regions.find(x=>x.id===e.rid);if(!r)return endPolyEdit();
  try{await api('regions/'+e.rid,{method:'PUT',body:{map_id:r.map_id,name:r.name,kind:r.kind,ridge_count:r.ridge_count,area_m2:r.area_m2,memo:r.memo,polygon:e.verts.map(p=>[Math.round(p[0]),Math.round(p[1])])}});
    r.polygon=e.verts.map(p=>[Math.round(p[0]),Math.round(p[1])]);
    endPolyEdit();feedback($('home-feedback'),'区画の形を保存しました')}
  catch(err){feedback($('home-feedback'),'保存できませんでした: '+err.message,1)}}
function drawEditOverlay(svg){const e=S.polyEdit;if(!e)return;
  const pts=e.verts;
  const p=document.createElementNS('http://www.w3.org/2000/svg','polygon');
  p.setAttribute('points',pts.map(pt=>pt.join(',')).join(' '));
  p.setAttribute('fill','rgba(255,243,172,.25)');p.setAttribute('stroke','#d9a441');p.setAttribute('stroke-width','4');
  p.setAttribute('vector-effect','non-scaling-stroke');svg.appendChild(p);
  // midpoint "+" handles to insert vertices
  pts.forEach((a,i)=>{const b=pts[(i+1)%pts.length];const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;
    const m=document.createElementNS('http://www.w3.org/2000/svg','circle');
    m.setAttribute('cx',mx);m.setAttribute('cy',my);m.setAttribute('r',8);m.setAttribute('class','edge-insert');
    m.style.cursor='copy';m.title='クリックで頂点を追加';
    m.onclick=ev=>{ev.stopPropagation();e.verts.splice(i+1,0,[mx,my]);e.vi=i+1;redrawOverlay()};svg.appendChild(m)});
  pts.forEach((pt,i)=>{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');
    c.setAttribute('cx',pt[0]);c.setAttribute('cy',pt[1]);c.setAttribute('r',12);
    c.setAttribute('class','vertex'+(e.vi===i?' chosen':''));
    c.style.cursor='move';c.dataset.vertex=i;
    c.addEventListener('pointerdown',ev=>{ev.preventDefault();ev.stopPropagation();e.vi=i;S.drag={i,svg};c.setPointerCapture?.(ev.pointerId)});
    c.onclick=ev=>{ev.stopPropagation();e.vi=i;redrawOverlay()};
    svg.appendChild(c)})}
function redrawOverlay(){const svg=$('map-world')?.querySelector('svg');if(!svg)return;
  svg.querySelectorAll('.vertex,.edge-insert,polygon[data-edit]').forEach(n=>{});
  // simplest: rebuild overlay portion — remove last overlay nodes and redraw
  buildMap()}
function mapPointOf(svg,ev){const rct=svg.getBoundingClientRect();
  return [(ev.clientX-rct.left)/rct.width*svg.viewBox.baseVal.width,(ev.clientY-rct.top)/rct.height*svg.viewBox.baseVal.height]}
// ---------- equipment / settings ----------
function renderEquip(){const sel=$('machine-select');const prev=S.equipSel||+sel.value;S.equipSel=null;sel.innerHTML=S.equipment.map(e=>`<option value="${e.id}">${e.name}</option>`).join('')||'<option value="">機具がありません</option>';
  if(prev&&S.equipment.some(x=>x.id===prev))sel.value=prev;
  const eid=+sel.value||S.equipment[0]?.id;const eq=S.equipment.find(x=>x.id===eid);

  const logs=S.maintenance.filter(l=>l.equipment_id===eid);
  const last=logs[0];
  const tt=$('maintenance-title');if(tt&&eq)tt.textContent=`${eq.name}の点検を記録`
  if(eq)$('machine-facts').innerHTML=[['機具名',eq.name],['型式',eq.model||'—'],['前回の点検',last?fmt(last.date):'—'],['前回の作業',last&&last.work_content?last.work_content:'—'],['次回の目安',last&&last.next_note?last.next_note:'—']].map(([k,v])=>`<div><dt class="meta">${k}</dt><dd><b>${v}</b></dd></div>`).join('');
  $('machine-logs').innerHTML=logs.length?logs.map(l=>`<li><span class="meta">${fmt(l.date)}${l.author?' · 入力者 '+l.author:''}</span><br><b>${l.work_content||''}</b>${l.next_note?'<br><span class="meta">次回目安: '+l.next_note+'</span>':''}${l.memo?'<br><span class="meta">'+l.memo+'</span>':''}</li>`).join(''):'<li class="meta">点検記録はまだありません</li>'}
function renderSettings(){
  $('maps-list').innerHTML=S.maps.map(m=>`<li><b>${m.name}</b> <span class="meta">(${m.image})</span>${m.id!==1?` <button type="button" data-delmap="${m.id}">削除</button>`:''}</li>`).join('');
  document.querySelectorAll('[data-delmap]').forEach(b=>b.onclick=async()=>{if(confirm('この地図を削除しますか？区画は履歴として残ります')){await api('maps/'+b.dataset.delmap,{method:'DELETE'});S.maps=await api('maps');S.regions=await api('regions');renderAll()}});
  $('members-list').innerHTML=S.members.map(m=>`<li>${m.name}${m.role==='admin'?' <span class="meta">管理者</span>':''}${m.disabled?' <span class="meta">(停止中)</span>':''}${isAdmin()&&m.id!==S.me.id?` <button type="button" data-dismem="${m.id}">${m.disabled?'再有効化':'停止する'}</button>`:''}</li>`).join('');
  document.querySelectorAll('[data-dismem]').forEach(b=>b.onclick=async()=>{const m=S.members.find(x=>x.id==b.dataset.dismem);await api('members/'+b.dataset.dismem+'/disabled',{body:{disabled:!m.disabled}});S.members=await api('members');renderSettings()});
  if(isAdmin())api('admin/invites').then(vs=>{$('invites-list').innerHTML=vs.map(v=>`<li><code>${v.code}</code> <span class="meta">${v.used_at?'使用済み':'〜'+v.expires_at.slice(0,10)}</span></li>`).join('')||'<li class="meta">未発行</li>'}).catch(()=>{});
  api('settings').then(st=>{const f=$('farm-form');f.lat.value=st.farm_lat||'';f.lon.value=st.farm_lon||'';S.farm=st}).catch(()=>{})}
function refreshMapSelect(){$('map-choice').hidden=S.maps.length<2;$('map-select').innerHTML=S.maps.map(m=>`<option value="${m.id}" ${m.id===S.mapId?'selected':''}>${m.name}</option>`).join('')}
function renderPerson(){const me=S.me;if(!me)return;S.person=me.name;$('person-name').textContent=me.name;$('person-badge').textContent=me.role==='admin'?'管理者':''}
// ---------- router ----------
const PAGES=['home','areas','detail','work','equipment','settings'];
function route(){saving=false;const wb=$('work-save');if(wb)wb.disabled=false;let h=location.hash.slice(1)||'home';if(h.startsWith('detail/')){S.sel=+h.split('/')[1]||S.sel;h='detail'}
  PAGES.forEach(p=>$(p).hidden=p!==h);
  document.querySelectorAll('[data-nav]').forEach(a=>{a.setAttribute('aria-current',a.getAttribute('href')==='#'+h?'page':'false');if(a.getAttribute('aria-current')==='false')a.removeAttribute('aria-current')});
  if(h==='detail'||h==='areas'||h==='home')S.backTo='#'+h;
  if(h!=='work'&&h!=='')S.editLog=null;
  if(h==='detail')renderDetail();if(h==='work')renderWorkForm();if(h==='equipment')renderEquip();if(h==='settings')renderSettings();
  window.scrollTo(0,0)}
function renderAll(){buildMap();applyZoom();renderLists();renderSel();renderRecent();renderVisList()}
async function boot(){await load();
  $('today-date').textContent=new Date().toLocaleDateString('ja-JP',{year:'numeric',month:'long',day:'numeric',weekday:'short'});
  kindSel($('home-kind'),1);kindSel($('areas-kind'),1);
  $('home-search').oninput=renderLists;$('home-kind').onchange=renderLists;$('areas-search').oninput=renderLists;$('areas-kind').onchange=renderLists;
  document.querySelectorAll('[data-zoom]').forEach(b=>b.onclick=()=>{const d=+b.dataset.zoom;S.zoom=d===0?100:Math.max(100,Math.min(300,S.zoom+d));applyZoom()});
  $('draw-toggle').onclick=toggleDraw;
  $('poly-edit-toggle').onclick=()=>S.polyEdit?endPolyEdit():startPolyEdit();
  $('poly-cancel').onclick=endPolyEdit;
  $('poly-save').onclick=savePolyEdit;
  $('vertex-delete').onclick=()=>{const e=S.polyEdit;if(e&&e.vi>=0&&e.verts.length>3){e.verts.splice(e.vi,1);e.vi=-1;buildMap()}};
  $('vis-all').onclick=()=>{S.vis=null;renderVisList();buildMap()};
  $('vis-none').onclick=()=>{S.vis=new Set();renderVisList();buildMap()};
  $('map-world').addEventListener('pointermove',e=>{if(!S.drag||!S.polyEdit)return;const svg=S.drag.svg;const[mx,my]=mapPointOf(svg,e);S.polyEdit.verts[S.drag.i]=[mx,my];
    const poly=svg.querySelector('polygon[fill="rgba(255,243,172,.25)"]');if(poly)poly.setAttribute('points',S.polyEdit.verts.map(pt=>pt.join(',')).join(' '));
    const c=svg.querySelector(`.vertex[data-vertex="${S.drag.i}"]`);if(c){c.setAttribute('cx',mx);c.setAttribute('cy',my)}});
  $('map-world').addEventListener('pointerup',()=>{if(S.drag){S.drag=null;buildMap()}});
  // map events after world is built (delegate on container)
  $('map-world').addEventListener('click',e=>{if(S.drawing){const svg=e.currentTarget.querySelector('svg');if(svg)svgClick({currentTarget:svg,clientX:e.clientX,clientY:e.clientY})}});
  $('map-world').addEventListener('dblclick',svgDbl);
  renderPerson();
  refreshMapSelect();
  $('map-select').onchange=e=>{S.mapId=+e.target.value;buildMap()}
  $('work-form').onsubmit=saveWork;$('work-form').area.onchange=fAreaChange;
  $('work-delete').onclick=async()=>{if(S.editLog&&confirm('この記録を削除しますか？')){await api('work-logs/'+S.editLog.id,{method:'DELETE'});S.logs=await api('work-logs');S.editLog=null;renderRecent();location.hash=S.backTo||'#home'}};
  $('plant-form').planted.value=today();
  $('plant-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;await api('crops',{body:{region_id:S.sel,name:f.cropName.value,planted_on:f.planted.value,expected_harvest_note:f.note.value||null,author:S.person}});S.crops=await api('crops');f.reset();f.planted.value=today();feedback($('plant-feedback'),'作付けを保存しました');renderDetail();renderLists();renderSel()};
  $('machine-select').onchange=renderEquip;
  $('machine-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;await api('equipment',{body:{name:f.machineName.value,model:f.model.value||null}});const nid=S.equipment.length?Math.max(...S.equipment.map(x=>x.id))+0:0;S.equipment=await api('equipment');S.equipSel=S.equipment.reduce((a,b)=>b.id>(a?a.id:0)?b:a,null)?.id;f.reset();renderEquip();feedback($('machine-feedback'),'機具を登録しました')};
  $('maintenance-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;const eid=+$('machine-select').value;if(!eid)return;
    await api('maintenance-logs',{body:{date:f.date.value,equipment_id:eid,work_content:f.content.value,memo:f.memo.value||null,next_note:f.next.value||null,author:S.person}});S.maintenance=await api('maintenance-logs');f.reset();f.date.value=today();renderEquip();feedback($('machine-feedback'),'点検を保存しました')};
  $('maintenance-form').date.value=today();
  $('image-mode').onchange=e=>{$('image-name-label').hidden=e.target.value==='replace';$('image-check').checked=false;$('image-apply').disabled=e.target.value==='replace';if($('image-file').files[0])$('image-file').dispatchEvent(new Event('change'))};
  $('image-file').onchange=e=>{const f=e.target.files[0];$('image-check').checked=false;$('image-apply').disabled=true;$('preview').innerHTML='';$('image-review').hidden=true;if(!f)return;
    const url=URL.createObjectURL(f);const tok=++S.imgTok;const im=new Image();im.src=url;im.onload=()=>{if(tok!==S.imgTok)return;
      const pv=$('preview');pv.innerHTML='';pv.style.position='relative';im.style.width='100%';im.style.display='block';pv.appendChild(im);
      const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');svg.setAttribute('viewBox',`0 0 ${im.naturalWidth} ${im.naturalHeight}`);svg.style.cssText='position:absolute;inset:0;width:100%;height:100%';
      const rep=$('image-mode').value==='replace';
      S.regions.filter(r=>rep&&r.map_id===1).forEach(r=>{const p=document.createElementNS('http://www.w3.org/2000/svg','polygon');p.setAttribute('points',r.polygon.map(pt=>pt.join(',')).join(' '));p.setAttribute('fill','rgba(255,225,122,.25)');p.setAttribute('stroke','#d9a441');p.setAttribute('stroke-width','4');svg.appendChild(p);
        const cx=r.polygon.reduce((a,pt)=>a+pt[0],0)/r.polygon.length,cy=r.polygon.reduce((a,pt)=>a+pt[1],0)/r.polygon.length;
        const t=document.createElementNS('http://www.w3.org/2000/svg','text');t.setAttribute('x',cx);t.setAttribute('y',cy);t.setAttribute('text-anchor','middle');t.setAttribute('style','font-size:40px;font-weight:700;fill:#18392e;paint-order:stroke;stroke:#fffefa;stroke-width:6px');t.textContent=regionNo(r)+' '+r.name;svg.appendChild(t)});
      pv.appendChild(svg);$('image-review').hidden=false;
      (function(){let sel=$('preview-region');if(!sel){sel=document.createElement('select');sel.id='preview-region';sel.style.marginTop='8px';pv.appendChild(sel)}sel.innerHTML='<option value="">区画を選択</option>'+S.regions.filter(x=>x.map_id===1).map((x,i)=>`<option value="${i}">${regionNo(x)} ${x.name}</option>`).join('');sel.onchange=()=>{const i=+sel.value;const p=svg.querySelectorAll('polygon')[i];if(p)p.onclick()}})();
      svg.querySelectorAll('polygon').forEach((p,i)=>{p.style.cursor='pointer';p.setAttribute('tabindex','0');p.setAttribute('role','button');p.onkeydown=ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();p.onclick()}};p.onclick=()=>{pv.dataset.selRegion=[...new Set(S.regions.filter(r=>r.map_id===1).map(r=>r.id))][i];svg.querySelectorAll('polygon').forEach(x=>x.setAttribute('fill','rgba(255,225,122,.25)'));p.setAttribute('fill','rgba(255,180,60,.5)')}});
      $('nudge-bar').hidden=false;nudgeMeta={svg,scale:im.naturalWidth/im.clientWidth}};
  };
  $('image-check').onchange=e=>{$('image-apply').disabled=!e.target.checked&&$('image-mode').value==='replace'};
  $('image-form').onsubmit=async ev=>{ev.preventDefault();const f=$('image-file').files[0];if(!f)return;
    const fd=new FormData();fd.append('name',$('image-name').value||f.name);fd.append('image',f);
    try{const url=$('image-mode').value==='replace'?'/api/maps/1/image':'/api/maps';
      const r=await fetch(url,{method:'POST',body:fd});if(!r.ok)throw new Error(r.status);
      if($('image-mode').value==='replace'){for(const rg of S.regions.filter(x=>x.map_id===1)){await api('regions/'+rg.id,{method:'PUT',body:{map_id:1,name:rg.name,kind:rg.kind,ridge_count:rg.ridge_count,area_m2:rg.area_m2,memo:rg.memo,polygon:rg.polygon}})}}
      S.maps=await api('maps');$('image-check').checked=false;$('image-apply').disabled=true;$('image-review').hidden=true;$('image-file').value='';
      feedback($('image-feedback'),$('image-mode').value==='replace'?'拠点の地図を差し替えました':'地図を追加しました（俯瞰図の選択肢に出ます）');refreshMapSelect();buildMap();renderSettings()}catch(e){feedback($('image-feedback'),'失敗しました: '+e.message,1)}};
  $('member-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;await api('members',{body:{name:f.memberName.value}});S.members=await api('members');f.reset();renderPerson();renderSettings()};
  document.querySelectorAll('a.button,nav a').forEach(a=>a.addEventListener('click',()=>{setTimeout(()=>{const h=location.hash.slice(1).split('/')[0]||'home';const t=document.querySelector('#'+h+' h1[tabindex]');if(t)t.focus({preventScroll:true})},50)}));
  $('skip-main').addEventListener('click',e=>{e.preventDefault();const t=document.querySelector('section:not([hidden]) h1[tabindex]');if(t){t.focus();t.scrollIntoView({block:'start'})}});
  window.addEventListener('hashchange',route);
  renderAll();route();renderCalendar();renderComms();renderPending();applyViewMode()}
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// ---------- auth ----------
const isAdmin=()=>S.me&&S.me.role==='admin';
function showLogin(){$('login-screen').hidden=false;$('app-shell').hidden=true}
function showApp(){$('login-screen').hidden=true;$('app-shell').hidden=false}
async function initAuth(){
  const st=await fetch('/api/setup-state').then(r=>r.json());
  $('setup-form').hidden=!st.needs_admin_setup;
  $('login-form').hidden=st.needs_admin_setup;
  const tf=$('setup-token-field'),ti=$('setup-form')?.setup_token,sb=$('setup-submit');
  if(tf&&ti){tf.hidden=!st.requires_setup_token;ti.required=!!st.requires_setup_token}
  if(sb)sb.disabled=!!st.setup_blocked;
  if(st.setup_blocked)feedback($('login-feedback'),'環境変数 ADMIN_SETUP_TOKEN が未設定のため初回管理者登録は無効です。Vercelに設定して再デプロイしてください。',1);
  try{S.me=await api('me')}catch{S.me=null}
  if(S.me){showApp();return true}
  showLogin();return false}
function bindAuth(){
  $('setup-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    try{await api('setup-admin',{body:{name:f.name.value,login_id:f.login_id.value,password:f.password.value,setup_token:f.setup_token?.value||null}});location.reload()}
    catch(e){feedback($('login-feedback'),e.message,1)}};
  $('login-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    try{await api('login',{body:{login_id:f.login_id.value,password:f.password.value}});location.reload()}
    catch(e){feedback($('login-feedback'),e.message,1)}};
  $('register-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    try{await api('register',{body:{code:f.code.value,name:f.name.value,login_id:f.login_id.value,password:f.password.value}});location.reload()}
    catch(e){feedback($('login-feedback'),e.message,1)}};
  $('logout-btn').onclick=async()=>{await api('logout');location.reload()}}
// ---------- comms ----------
function msgLine(m){const mine=S.me&&m.author_id===S.me.id;
  return `<li class="chat-item${mine?' mine':''}${m.urgent?' urgent':''}${m.kind==='system'?' sys':''}"><span class="meta">${esc(m.author)||'—'} · ${(m.created_at||'').slice(5,16).replace('T',' ')}</span>${m.urgent?' <span class="pill status-question">要確認</span>':''}<br><span class="bubble">${esc(m.body)}</span></li>`}
async function renderComms(){const el=$('comms-list');if(!el)return;
  try{const d=await api('messages');
    el.innerHTML=d.messages.length?d.messages.map(msgLine).join(''):'<li class="meta">連絡はまだありません</li>';
    $('comms-unread').textContent=d.unread?`未読 ${d.unread}`:'';
    el.scrollTop=el.scrollHeight;
    api('messages/read',{body:{scope:'home'}})}catch(e){el.innerHTML='<li class="meta">連絡を読めません</li>'}}
async function renderRComms(){const el=$('rcomms-list');if(!el||!S.sel)return;
  try{const d=await api('messages?region_id='+S.sel);
    el.innerHTML=d.messages.length?d.messages.map(msgLine).join(''):'<li class="meta">この区画の連絡はまだありません</li>';
    $('rcomms-unread').textContent=d.unread?`未読 ${d.unread}`:'';
    el.scrollTop=el.scrollHeight;
    api('messages/read',{body:{scope:'region:'+S.sel}})}catch(e){el.innerHTML='<li class="meta">連絡を読めません</li>'}}
// ---------- pending review ----------
function entityLabel(k){return{work_log:'作業記録',crop:'作付け',maintenance_log:'点検記録'}[k]||k}
async function renderPending(){const card=$('pending-card');if(!card||!isAdmin())return;
  const d=await api('review/pending').catch(()=>null);if(!d)return;
  const items=[];for(const k of['work_log','crop','maintenance_log'])d[k].forEach(r=>items.push({k,...r}));
  items.sort((a,b)=>(b.created_at||'').localeCompare(a.created_at||''));
  card.hidden=!items.length;$('pending-count').textContent=items.length?items.length+'件':'';
  $('pending-list').innerHTML=items.map(it=>{
    const desc=it.k==='work_log'?`${it.work_type} ${it.date}`:it.k==='crop'?`${it.name}`:`${it.work_content||''} ${it.date}`;
    return `<li>${statusPill(it.status)} <b>${entityLabel(it.k)}</b> ${desc} <span class="meta">by ${it.author||'—'}</span><br>
      <button type="button" data-ok="${it.k}:${it.id}">承認</button>
      <input class="rev-note" data-note="${it.k}:${it.id}" placeholder="メモ" maxlength="120">
      <button type="button" data-rej="${it.k}:${it.id}">差し戻し</button>
      <button type="button" data-ask="${it.k}:${it.id}">回答を求める</button></li>`}).join('');
  const act=async(btn,action)=>{const[k,id]=btn.dataset[action==='ok'?'ok':action==='reject'?'rej':'ask'].split(':');
    const note=document.querySelector(`[data-note="${k}:${id}"]`)?.value||null;
    await api('review',{body:{kind:k,id:+id,action,note}});S.logs=await api('work-logs');renderPending();renderRecent()};
  document.querySelectorAll('[data-ok]').forEach(b=>b.onclick=()=>act(b,'ok'));
  document.querySelectorAll('[data-rej]').forEach(b=>b.onclick=()=>act(b,'reject'));
  document.querySelectorAll('[data-ask]').forEach(b=>b.onclick=()=>act(b,'question'))}
// ---------- calendar ----------
let calCursor=new Date();
const WMO={0:'☀️',1:'🌤',2:'⛅',3:'☁️',45:'🌫',48:'🌫',51:'🌦',53:'🌦',55:'🌦',61:'🌧',63:'🌧',65:'🌧',66:'🌧',67:'🌧',71:'🌨',73:'🌨',75:'🌨',77:'🌨',80:'🌦',81:'🌦',82:'🌦',85:'🌨',86:'🌨',95:'⛈',96:'⛈',99:'⛈'};
async function fetchWeather(lat,lon,start,end){
  // forecast API covers recent past (~3mo) and future; archive only for older months (it lags ~5 days)
  const cutoff='2026-09-01';let out={};
  try{
    const useForecast=end>=cutoff;
    if(useForecast){
      // no start/end params: out-of-range end_date errors the whole call; filter locally instead
      const r=await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&past_days=92&forecast_days=16&daily=weathercode,temperature_2m_max,temperature_2m_min&timezone=Asia%2FTokyo`).then(r=>r.json());
      (r.daily?.time||[]).forEach((d,i)=>{if(d>=start&&d<=end)out[d]={code:r.daily.weathercode[i],max:r.daily.temperature_2m_max[i],min:r.daily.temperature_2m_min[i]}});
      if(start<cutoff){ // month spans the cutoff: archive for the older part
        const a=await fetch(`https://archive-api.open-meteo.com/v1/archive?latitude=${lat}&longitude=${lon}&start_date=${start}&end_date=${cutoff}&daily=weathercode,temperature_2m_max,temperature_2m_min&timezone=Asia%2FTokyo`).then(r=>r.json());
        (a.daily?.time||[]).forEach((d,i)=>out[d]={code:a.daily.weathercode[i],max:a.daily.temperature_2m_max[i],min:a.daily.temperature_2m_min[i]})
      }
    }else{
      const a=await fetch(`https://archive-api.open-meteo.com/v1/archive?latitude=${lat}&longitude=${lon}&start_date=${start}&end_date=${end}&daily=weathercode,temperature_2m_max,temperature_2m_min&timezone=Asia%2FTokyo`).then(r=>r.json());
      (a.daily?.time||[]).forEach((d,i)=>out[d]={code:a.daily.weathercode[i],max:a.daily.temperature_2m_max[i],min:a.daily.temperature_2m_min[i]})
    }
    // fill remaining days (beyond forecast range) with last year's same-day weather, marked as estimate
    const missing=[];for(let d=new Date(start+'T00:00:00');d<=new Date(end+'T00:00:00');d.setDate(d.getDate()+1)){
      const ds=d.toLocaleDateString('sv');if(!out[ds])missing.push(ds)}
    if(missing.length){
      const ys=missing[0].replace(/^\d{4}/,m=>String(+m-1)),ye=missing[missing.length-1].replace(/^\d{4}/,m=>String(+m-1));
      const a=await fetch(`https://archive-api.open-meteo.com/v1/archive?latitude=${lat}&longitude=${lon}&start_date=${ys}&end_date=${ye}&daily=weathercode,temperature_2m_max,temperature_2m_min&timezone=Asia%2FTokyo`).then(r=>r.json());
      (a.daily?.time||[]).forEach((d,i)=>{const ds=d.replace(/^\d{4}/,m=>String(+m+1));out[ds]={code:a.daily.weathercode[i],max:a.daily.temperature_2m_max[i],min:a.daily.temperature_2m_min[i],est:1}})}
  }catch(e){}
  return out}
let calWeather={};
async function renderCalendar(){const grid=$('cal-grid');if(!grid)return;
  const y=calCursor.getFullYear(),mo=calCursor.getMonth();
  const month=`${y}-${String(mo+1).padStart(2,'0')}`;
  $('cal-month').textContent=`${y}年${mo+1}月`;
  const data=await api('calendar?month='+month).catch(()=>({days:{}}));
  const first=new Date(y,mo,1),lastD=new Date(y,mo+1,0);
  let st=S.farm;if(!st){try{st=await api('settings');S.farm=st}catch{st={}}}
  $('cal-weather-note').hidden=!!(st&&st.farm_lat&&st.farm_lon);
  if(st&&st.farm_lat&&st.farm_lon){
    calWeather=await fetchWeather(st.farm_lat,st.farm_lon,`${month}-01`,lastD.toLocaleDateString('sv'))}else calWeather={};
  const heads=['日','月','火','水','木','金','土'];
  let html=heads.map((h,i)=>`<div class="cal-head${i===0?' sun':i===6?' sat':''}">${h}</div>`).join('');
  for(let i=0;i<first.getDay();i++)html+='<div class="cal-cell empty"></div>';
  for(let d=1;d<=lastD.getDate();d++){
    const ds=`${month}-${String(d).padStart(2,'0')}`;
    const day=data.days[ds]||{logs:[],prev:[]},w=calWeather[ds];
    html+=`<button type="button" class="cal-cell${ds===today()?' today':''}${w&&w.est?' est':''}" data-day="${ds}">
      <span class="cal-num">${d}</span>
      <span class="cal-w${w&&w.est?' est':''}"${w&&w.est?' title="昨年同日の実績（目安）"':''}>${w?`${WMO[w.code]||''}<small>${w.max!=null?Math.round(w.max)+'°':''}</small>`:''}</span>
      ${day.logs.length?`<span class="cal-dot" title="記録${day.logs.length}件"></span>`:''}
      ${day.prev.length?`<span class="cal-prev" title="過去の記録">↺</span>`:''}
    </button>`}
  grid.innerHTML=html;
  grid.querySelectorAll('[data-day]').forEach(c=>c.onclick=()=>showCalDay(c.dataset.day,data.days[c.dataset.day]||{logs:[],prev:[]}));
  renderGantt(start,end)}
// growth gantt aligned to the displayed month: bar = planted→(ended or today), diamond = expected harvest note if it looks like a date
function renderGantt(start,end){
  const el=$('cal-gantt');if(!el)return;
  const ms=d=>new Date(d+'T00:00:00').getTime();
  const m0=ms(start),m1=ms(end),span=m1-m0+1,now=ms(today());
  const pct=d=>Math.max(0,Math.min(100,((ms(d)-m0)/span)*100));
  const rows=S.crops.filter(c=>!c.ended||(c.ended_on&&c.ended_on>=start)).map(c=>{
    if(c.planted_on>end)return'';
    const r=S.regions.find(x=>x.id===c.region_id);
    const barEnd=(c.ended&&c.ended_on)?c.ended_on:(now>m1?end:today());
    const l=pct(c.planted_on<start?start:c.planted_on),rgt=pct(barEnd);
    const grown=Math.max(0,Math.round((Math.min(now,ms(barEnd))-ms(c.planted_on))/864e5));
    let mark='';
    const m=c.expected_harvest_note&&c.expected_harvest_note.match(/\d{4}-\d{2}-\d{2}/);
    if(m&&m[0]>=start&&m[0]<=end)mark=`<span class="g-harv" style="left:${pct(m[0])}%" title="収穫目安 ${m[0].slice(5).replace('-','/')}">◆</span>`;
    const todayMark=now>=m0&&now<=m1?`<span class="g-today" style="left:${pct(today())}%" title="今日"></span>`:'';
    return `<div class="g-row"><span class="g-label">${esc(r?r.name:'?')}<br><b>${esc(c.name)}</b><span class="meta">${c.planted_on.slice(5).replace('-','/')}〜 ${grown}日目${c.ended?'（終了）':''}</span></span><span class="g-track">${todayMark}<span class="g-bar" style="left:${l}%;width:${Math.max(1,rgt-l)}%"></span>${mark}</span></div>`}).filter(Boolean);
  el.innerHTML=rows.length?rows.join(''):'<p class="meta">この月に生育中の作付けはありません</p>'}
function showCalDay(ds,day){const el=$('cal-day');el.hidden=false;
  const w=calWeather[ds];
  el.innerHTML=`<div class="row"><h3>${ds.slice(5).replace('-','/')}（${['日','月','火','水','木','金','土'][new Date(ds+'T00:00:00').getDay()]}）</h3>
    <button type="button" class="ghost" id="cal-close" aria-label="閉じる">✕</button></div>
    <div class="row"><span class="cal-w big">${w?`${WMO[w.code]||''} ${w.min!=null?Math.round(w.min):'—'}° / ${w.max!=null?Math.round(w.max):'—'}°${w.est?' <small class="meta">（昨年同日の実績）</small>':''}`:''}</span></div>
    ${day.logs.length?`<h4>この日の記録</h4><ul class="clean mini-logs">${day.logs.map(l=>`<li><b>${l.work_type}</b> <span class="meta">${l.region||''} · ${l.author||''}</span>${l.memo?'<br>'+l.memo:''}</li>`).join('')}</ul>`:'<p class="meta">この日の記録はありません</p>'}
    ${day.prev.length?`<h4>去年以前のこの時期</h4><ul class="clean mini-logs">${day.prev.map(l=>`<li><span class="meta">${l.date} · ${l.author||''}</span><br><b>${l.work_type}</b> <span class="meta">${l.region||''}</span>${l.memo?'<br>'+l.memo:''}</li>`).join('')}</ul>`:''}`;
  $('cal-close').onclick=()=>{el.hidden=true;el.blur()};
  el.onkeydown=ev=>{if(ev.key==='Escape')el.hidden=true};
  el.querySelector('h3')?.setAttribute('tabindex','-1');
  el.querySelector('h3')?.focus()}
// ---------- view mode (PC: non-admin はビューモード) ----------
function applyViewMode(){
  if(isAdmin())return;
  const wide=matchMedia('(min-width: 900px)').matches;
  document.body.classList.toggle('view-only',wide);
  if(wide){
    ['draw-toggle','poly-edit-toggle','poly-edit-bar','vis-filter','work-delete','machine-form','maintenance-form','image-form','member-form','invite-wrap','pw-form'].forEach(id=>{const el=$(id);if(el)el.style.display='none'});
    document.querySelectorAll('.presets').forEach(e=>e.style.display='none');
    document.querySelectorAll('[data-end],[data-edit]').forEach(e=>e.style.display='none');
    const add=$('home-add');if(add)add.textContent='作業の記録はスマホから'}}
// ---------- extra form bindings ----------
function bindExtra(){
  $('comms-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    await api('messages',{body:{body:f.body.value,urgent:f.urgent.checked?1:0}});f.reset();renderComms()};
  $('rcomms-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    await api('messages',{body:{body:f.body.value,region_id:S.sel,audience:f.audience.value,urgent:f.urgent.checked?1:0}});f.reset();renderRComms()};
  paintThemeBtn();
  $('theme-toggle').onclick=()=>{const d=document.documentElement;d.dataset.theme=d.dataset.theme==='dark'?'light':'dark';localStorage.setItem('theme',d.dataset.theme);paintThemeBtn()};
  $('cal-open').onclick=()=>{$('calendar-card').hidden=false;renderCalendar();$('cal-close-main').focus()};
  $('cal-close-main').onclick=()=>{$('calendar-card').hidden=true};
  $('calendar-card').addEventListener('keydown',ev=>{if(ev.key==='Escape')$('calendar-card').hidden=true});
  $('cal-prev').onclick=()=>{calCursor=new Date(calCursor.getFullYear(),calCursor.getMonth()-1,1);$('cal-day').hidden=true;renderCalendar()};
  $('cal-next').onclick=()=>{calCursor=new Date(calCursor.getFullYear(),calCursor.getMonth()+1,1);$('cal-day').hidden=true;renderCalendar()};
  $('farm-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    try{await api('settings',{method:'PUT',body:{farm_lat:f.lat.value||null,farm_lon:f.lon.value||null}});S.farm={farm_lat:f.lat.value,farm_lon:f.lon.value};feedback($('farm-feedback'),'保存しました')}catch(e){feedback($('farm-feedback'),e.message,1)}};
  $('invite-btn').onclick=async()=>{const r=await api('admin/invites',{body:{}});feedback($('farm-feedback'),`招待コード: ${r.code}`);renderSettings()};
  $('pw-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;
    try{await api('me/password',{body:{old:f.old.value,new:f.new.value}});f.reset();feedback($('pw-feedback'),'変更しました')}catch(e){feedback($('pw-feedback'),e.message,1)}}}
// ---------- patched renderDetail to include comms ----------
const _renderDetail=renderDetail;
renderDetail=function(){_renderDetail();renderRComms()};

(async()=>{
  bindAuth();
  if(await initAuth()){boot2()}
})();
async function boot2(){bindExtra();await boot()}
