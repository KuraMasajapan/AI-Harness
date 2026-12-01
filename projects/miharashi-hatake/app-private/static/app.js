const $=id=>document.getElementById(id);
const api=async(p,o)=>{const r=await fetch('/api/'+p,o?{method:o.method||'POST',headers:{'Content-Type':'application/json'},body:o.body?JSON.stringify(o.body):undefined}:undefined);if(!r.ok)throw new Error((await r.json().catch(()=>({}))).detail||r.status);return r.json()};
const KIND_LABEL={tanbo:'田んぼ',hatake:'畑',takeyabu:'竹やぶ',other:'その他'};
const PRESETS=['水管理','水やり','除草','施肥','防除','その他'];
const WORK_TYPES=['水管理','水やり','除草','施肥','防除','収穫','その他'];
let S={maps:[],regions:[],crops:[],logs:[],members:[],equipment:[],maintenance:[],mapId:1,sel:null,zoom:100,editLog:null,drawing:false,verts:[]};
const today=()=>new Date().toLocaleDateString('sv');
const regionNo=r=>String(S.regions.indexOf(r)+1).padStart(2,'0');
const regionCrops=rid=>S.crops.filter(c=>c.region_id===rid);
const activeCrops=rid=>regionCrops(rid).filter(c=>!c.ended);
const isFallow=r=>regionCrops(r.id).length>0&&activeCrops(r.id).length===0;
const cropNames=r=>activeCrops(r.id).map(c=>c.name).join('・')||'—';
function fmt(d){if(!d)return'';const t=new Date(d+'T00:00:00'),now=new Date(today()+'T00:00:00'),diff=Math.round((now-t)/864e5);return diff===0?'今日':diff===1?'昨日':d.slice(5).replace('-','/')}
async function load(){const[m,rg,c,l,mb,eq,mt]=await Promise.all([api('maps'),api('regions'),api('crops'),api('work-logs'),api('members'),api('equipment'),api('maintenance-logs')]);Object.assign(S,{maps:m,regions:rg,crops:c,logs:l,members:mb,equipment:eq,maintenance:mt});
  if(!S.regions.some(r=>r.id===S.sel))S.sel=S.regions[0]?.id??null;}
function kindSel(el,any){el.innerHTML=(any?'<option value="">すべての種類</option>':'')+Object.entries(KIND_LABEL).map(([k,v])=>`<option value="${k}">${v}</option>`).join('')}
function feedback(el,msg,err){el.textContent=msg;el.dataset.error=err?'true':'false';if(!err)setTimeout(()=>{if(el.textContent===msg)el.textContent=''},4000)}
// ---------- map ----------
function currentMap(){return S.maps.find(m=>m.id===S.mapId)||S.maps[0]}
function buildMap(){const w=$('map-world');w.innerHTML='';const mp=currentMap();if(!mp)return;
  const img=new Image();img.src='/'+mp.image;img.alt=mp.name;
  img.onload=()=>{const ar=img.naturalWidth/img.naturalHeight;w.style.aspectRatio=String(ar);
    w.appendChild(img);
    const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
    svg.setAttribute('viewBox',`0 0 ${img.naturalWidth} ${img.naturalHeight}`);
    svg.style.cssText='position:absolute;inset:0;width:100%;height:100%';
    w.appendChild(svg);
    S.regions.filter(r=>r.map_id===mp.id).forEach(r=>{
      const p=document.createElementNS('http://www.w3.org/2000/svg','polygon');
      p.setAttribute('points',r.polygon.map(pt=>pt.join(',')).join(' '));
      const hl=S.sel===r.id;
      p.setAttribute('fill',hl?'rgba(255,225,122,.45)':'rgba(249,245,195,.15)');
      p.setAttribute('stroke',hl?'#d9a441':'rgba(255,255,255,.7)');p.setAttribute('stroke-width','3');
      p.style.cursor='pointer';p.onclick=e=>{e.stopPropagation();select(r.id)};
      svg.appendChild(p);
      const cx=r.polygon.reduce((a,pt)=>a+pt[0],0)/r.polygon.length,cy=r.polygon.reduce((a,pt)=>a+pt[1],0)/r.polygon.length;
      const lb=document.createElement('button');lb.className='map-label';lb.dataset.kind=KIND_LABEL[r.kind]||'その他';
      lb.style.left=(cx/img.naturalWidth*100)+'%';lb.style.top=(cy/img.naturalHeight*100)+'%';
      lb.setAttribute('aria-pressed',hl?'true':'false');lb.innerHTML=`<span class="number">${regionNo(r)}</span> <span class="pin-name">${r.name}</span>`;
      lb.onclick=()=>select(r.id);w.appendChild(lb);});
    // 拠点ラベル(地図の北側中央に固定表示)
    if(mp.id===1){const hb=document.createElement('button');hb.className='map-label';hb.dataset.kind='拠点';hb.style.left='50%';hb.style.top='9%';hb.innerHTML='⌂ 機具台帳';hb.onclick=()=>location.hash='#equipment';w.appendChild(hb)}
  };
  img.onerror=()=>{$('map-error').hidden=false};
}
function applyZoom(){$('map-world').style.width=S.zoom+'%';$('zoom-value').textContent=`表示倍率 ${S.zoom}%`}
// ---------- lists ----------
function rowFor(r){const li=document.createElement('li');li.dataset.kind=KIND_LABEL[r.kind]||'その他';
  const a=document.createElement('a');a.className='area-row';a.href='#detail';a.setAttribute('aria-pressed',S.sel===r.id?'true':'false');
  a.innerHTML=`<span class="number">${regionNo(r)}</span><span class="area-name">${r.name}<small>${KIND_LABEL[r.kind]||r.kind}${r.ridge_count?' · 畝'+r.ridge_count:''} · ${isFallow(r)?'休閑中':cropNames(r)}</small></span><span class="selected-word">選択中</span>`;
  a.onclick=()=>{select(r.id)};li.appendChild(a);return li}
function filtered(q,k){return S.regions.filter(r=>(!k||r.kind===k)&&(!q||(r.name+cropNames(r)).includes(q)))}
function renderLists(){const q1=$('home-search').value.trim(),k1=$('home-kind').value,f1=filtered(q1,k1);
  $('home-list').innerHTML='';f1.forEach(r=>$('home-list').appendChild(rowFor(r)));
  $('home-count').textContent=`${f1.length} / ${S.regions.length} 区画`;
  const q2=$('areas-search').value.trim(),k2=$('areas-kind').value,f2=filtered(q2,k2);
  $('areas-list').innerHTML='';f2.forEach(r=>$('areas-list').appendChild(rowFor(r)));
  $('areas-count').textContent=`${f2.length} 区画が見つかりました`}
function select(id){S.sel=id;const r=S.regions.find(x=>x.id===id);renderAll()}
// ---------- quick record ----------
async function quickLog(rid,type,fb){try{await api('work-logs',{body:{date:today(),region_id:rid,work_type:type,author:S.person}});
  S.logs=await api('work-logs');renderRecent();feedback(fb,`${type}を記録しました`)}catch(e){feedback(fb,'保存できませんでした: '+e.message,1)}}
function presetBar(el,rid,fb){el.innerHTML='';PRESETS.forEach(t=>{const b=document.createElement('button');b.type='button';b.textContent=t+'を記録';b.onclick=()=>quickLog(rid,t,fb);el.appendChild(b)})}
function renderRecent(){$('recent').innerHTML='';S.logs.slice(0,8).forEach(l=>{const r=S.regions.find(x=>x.id===l.region_id);const li=document.createElement('li');
  li.innerHTML=`${fmt(l.date)} <b>${r?r.name:'?'}</b> · ${l.work_type}${l.memo?'（'+l.memo+'）':''}<br><span class="meta">入力者 ${l.author||'—'}</span>`;$('recent').appendChild(li)})}
function renderSel(){const r=S.regions.find(x=>x.id===S.sel);
  $('selected-name').textContent=r?`${regionNo(r)} ${r.name}`:'区画を選んでください';
  $('selected-meta').textContent=r?`${KIND_LABEL[r.kind]||r.kind}${r.ridge_count?' · 畝'+r.ridge_count:''} · ${isFallow(r)?'休閑中':cropNames(r)}`:'';
  $('map-selection').textContent=r?`選択中: ${r.name}`:'';
  if(r)presetBar($('home-presets'),r.id,$('home-feedback'))}
// ---------- detail ----------
function renderDetail(){const r=S.regions.find(x=>x.id===S.sel);if(!r)return;
  $('detail-title').textContent=`${regionNo(r)} ${r.name}`;
  $('detail-state').textContent=isFallow(r)?'休閑中':'作付け中';$('detail-state').className='pill'+(isFallow(r)?' fallow':'');
  $('facts').innerHTML=[['種類',KIND_LABEL[r.kind]||r.kind],['畝',r.ridge_count??'—'],['面積',r.area_m2?r.area_m2+' m²':'—'],['地図',(S.maps.find(m=>m.id===r.map_id)||{}).name||'—']].map(([k,v])=>`<div><dt class="meta">${k}</dt><dd><b>${v}</b></dd></div>`).join('');
  const ac=activeCrops(r.id),ec=regionCrops(r.id).filter(c=>c.ended);
  $('plant-active').innerHTML=ac.length?ac.map(c=>`<li><b>${c.name}</b><br><span class="meta">植付け ${c.planted_on||'—'}${c.expected_harvest_note?' · '+c.expected_harvest_note:''}</span><br><button type="button" data-end="${c.id}">この作付けを終了</button></li>`).join(''):'<li class="meta">作付けなし</li>';
  $('plant-ended').innerHTML=ec.map(c=>`<li>${c.name} <span class="meta">（${c.planted_on||'—'}）</span></li>`).join('')||'<li class="meta">なし</li>';
  document.querySelectorAll('[data-end]').forEach(b=>b.onclick=async()=>{await api(`crops/${b.dataset.end}`,{method:'PUT',body:{ended:1}});S.crops=await api('crops');renderDetail();renderLists();renderSel()});
  presetBar($('detail-presets'),r.id,$('detail-feedback'));
  const logs=S.logs.filter(l=>l.region_id===r.id);
  $('detail-logs').innerHTML=logs.length?logs.map(l=>`<li>${fmt(l.date)} <b>${l.work_type}</b>${l.memo?' · '+l.memo:''}<br><span class="meta">入力者 ${l.author||'—'}</span> <button type="button" data-edit="${l.id}">訂正</button></li>`).join(''):'<li class="meta">記録はまだありません</li>';
  document.querySelectorAll('[data-edit]').forEach(b=>b.onclick=()=>{S.editLog=S.logs.find(l=>l.id==b.dataset.edit);location.hash='#work'})}
// ---------- work form ----------
function renderWorkForm(){const f=$('work-form');const e=S.editLog;
  $('work-author').textContent=`入力者: ${S.person||'—'}（右上で切り替えられます）`;
  f.date.value=e?e.date:today();
  f.area.innerHTML=S.regions.map(r=>`<option value="${r.id}" ${S.sel===r.id||(e&&e.region_id===r.id)?'selected':''}>${regionNo(r)} ${r.name}</option>`).join('');
  const selRid=+(e?e.region_id:(f.area.value||S.sel))||S.sel;
  const crops=activeCrops(selRid);
  f.crop.innerHTML='<option value="">（作付けと結びつけない）</option>'+crops.map(c=>`<option value="${c.id}" ${e&&e.crop_id===c.id?'selected':''}>${c.name}</option>`).join('');
  f.crop.onchange=null;
  $('work-types').innerHTML=WORK_TYPES.map(t=>`<label><input type="radio" name="wtype" value="${t}" ${e&&e.work_type===t?'checked':''}>${t}</label>`).join('');
  document.querySelectorAll('[name=wtype]').forEach(r=>r.onchange=()=>{$('harvest-fields').hidden=document.querySelector('[name=wtype]:checked')?.value!=='収穫'});
  $('harvest-fields').hidden=!(e&&e.work_type==='収穫');
  f.memo.value=e?.memo||'';$('work-delete').hidden=!e;
  $('work-save').textContent=e?'訂正を保存する':'保存する';$('work-feedback').textContent=''}
fAreaChange=()=>{const f=$('work-form');const crops=activeCrops(+f.area.value);f.crop.innerHTML='<option value="">（作付けと結びつけない）</option>'+crops.map(c=>`<option value="${c.id}">${c.name}</option>`).join('')};
async function saveWork(ev){ev.preventDefault();const f=$('work-form');const type=document.querySelector('[name=wtype]:checked')?.value;
  if(!type)return feedback($('work-feedback'),'作業の種類を選んでください',1);
  const body={date:f.date.value,region_id:+f.area.value,crop_id:f.crop.value?+f.crop.value:null,work_type:type,memo:f.memo.value||null,author:S.person};
  try{
    if(S.editLog)await api('work-logs/'+S.editLog.id,{method:'PUT',body});else await api('work-logs',{body});
    if(type==='収穫'&&body.crop_id)await api('harvests',{body:{date:body.date,crop_id:body.crop_id,amount:f.amount.value?+f.amount.value:null,unit:f.unit.value,memo:body.memo}});
    S.logs=await api('work-logs');S.editLog=null;renderRecent();
    feedback($('work-feedback'),'保存しました');setTimeout(()=>location.hash='#home',800)}
  catch(e){feedback($('work-feedback'),'保存できませんでした: '+e.message,1)}}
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
// ---------- equipment / settings ----------
function renderEquip(){const sel=$('machine-select');sel.innerHTML=S.equipment.map(e=>`<option value="${e.id}">${e.name}</option>`).join('')||'<option value="">機具がありません</option>';
  const eid=+sel.value||S.equipment[0]?.id;const eq=S.equipment.find(x=>x.id===eid);
  $('machine-facts').innerHTML=eq?[['機具名',eq.name],['型式',eq.model||'—'],['導入',eq.acquired_on||'—'],['メモ',eq.note||'—']].map(([k,v])=>`<div><dt class="meta">${k}</dt><dd><b>${v}</b></dd></div>`).join(''):'';
  const logs=S.maintenance.filter(l=>l.equipment_id===eid);
  $('machine-logs').innerHTML=logs.length?logs.map(l=>`<li>${fmt(l.date)} <b>${l.work_content||''}</b>${l.memo?' · '+l.memo:''}</li>`).join(''):'<li class="meta">点検記録はまだありません</li>'}
function renderSettings(){
  $('maps-list').innerHTML=S.maps.map(m=>`<li><b>${m.name}</b> <span class="meta">(${m.image})</span>${m.id!==1?` <button type="button" data-delmap="${m.id}">削除</button>`:''}</li>`).join('');
  document.querySelectorAll('[data-delmap]').forEach(b=>b.onclick=async()=>{if(confirm('この地図と区画を削除しますか？')){await api('maps/'+b.dataset.delmap,{method:'DELETE'});S.maps=await api('maps');S.regions=await api('regions');renderAll()}});
  $('members-list').innerHTML=S.members.map(m=>`<li>${m.name} <button type="button" data-delmem="${m.id}">削除</button></li>`).join('');
  document.querySelectorAll('[data-delmem]').forEach(b=>b.onclick=async()=>{await api('members/'+b.dataset.delmem,{method:'DELETE'});S.members=await api('members');renderPerson()})}
function renderPerson(){const sel=$('person');const keep=S.person||localStorage.getItem('person');sel.innerHTML=S.members.map(m=>`<option ${m.name===keep?'selected':''}>${m.name}</option>`).join('');S.person=sel.value||S.members[0]?.name}
// ---------- router ----------
const PAGES=['home','areas','detail','work','equipment','settings'];
function route(){let h=location.hash.slice(1)||'home';if(h.startsWith('detail/')){S.sel=+h.split('/')[1]||S.sel;h='detail'}
  PAGES.forEach(p=>$(p).hidden=p!==h);
  document.querySelectorAll('[data-nav]').forEach(a=>{a.setAttribute('aria-current',a.getAttribute('href')==='#'+h?'page':'false');if(a.getAttribute('aria-current')==='false')a.removeAttribute('aria-current')});
  if(h==='detail')renderDetail();if(h==='work')renderWorkForm();if(h==='equipment')renderEquip();if(h==='settings')renderSettings();
  window.scrollTo(0,0)}
function renderAll(){buildMap();applyZoom();renderLists();renderSel();renderRecent()}
async function boot(){await load();
  $('today-date').textContent=new Date().toLocaleDateString('ja-JP',{year:'numeric',month:'long',day:'numeric',weekday:'short'});
  kindSel($('home-kind'),1);kindSel($('areas-kind'),1);
  $('home-search').oninput=renderLists;$('home-kind').onchange=renderLists;$('areas-search').oninput=renderLists;$('areas-kind').onchange=renderLists;
  $('person').onchange=e=>{S.person=e.target.value;localStorage.setItem('person',S.person)};
  document.querySelectorAll('[data-zoom]').forEach(b=>b.onclick=()=>{const d=+b.dataset.zoom;S.zoom=d===0?100:Math.max(50,Math.min(300,S.zoom+d));applyZoom()});
  $('draw-toggle').onclick=toggleDraw;
  // map events after world is built (delegate on container)
  $('map-world').addEventListener('click',e=>{if(S.drawing){const svg=e.currentTarget.querySelector('svg');if(svg)svgClick({currentTarget:svg,clientX:e.clientX,clientY:e.clientY})}});
  $('map-world').addEventListener('dblclick',svgDbl);
  // multiple maps: show chooser when >1
  if(S.maps.length>1){$('map-choice').hidden=false;$('map-select').innerHTML=S.maps.map(m=>`<option value="${m.id}">${m.name}</option>`).join('');$('map-select').onchange=e=>{S.mapId=+e.target.value;buildMap()}}
  $('work-form').onsubmit=saveWork;$('work-form').area.onchange=fAreaChange;
  $('work-delete').onclick=async()=>{if(S.editLog&&confirm('この記録を削除しますか？')){await api('work-logs/'+S.editLog.id,{method:'DELETE'});S.logs=await api('work-logs');S.editLog=null;renderRecent();location.hash='#home'}};
  $('plant-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;await api('crops',{body:{region_id:S.sel,name:f.cropName.value,planted_on:f.planted.value,expected_harvest_note:f.note.value||null}});S.crops=await api('crops');f.reset();feedback($('plant-feedback'),'作付けを保存しました');renderDetail();renderLists();renderSel()};
  $('machine-select').onchange=renderEquip;
  $('machine-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;await api('equipment',{body:{name:f.machineName.value,model:f.model.value||null}});S.equipment=await api('equipment');f.reset();renderEquip();feedback($('machine-feedback'),'機具を登録しました')};
  $('maintenance-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;const eid=+$('machine-select').value;if(!eid)return;const note=f.next.value?`${f.content.value}（次回目安: ${f.next.value}）`:f.content.value;
    await api('maintenance-logs',{body:{date:f.date.value,equipment_id:eid,work_content:note,memo:f.memo.value||null}});S.maintenance=await api('maintenance-logs');f.reset();f.date.value=today();renderEquip();feedback($('machine-feedback'),'点検を保存しました')};
  $('maintenance-form').date.value=today();
  $('image-mode').onchange=e=>{$('image-name-label').hidden=e.target.value!=='add'};
  $('image-form').onsubmit=async ev=>{ev.preventDefault();const f=$('image-file').files[0];if(!f)return;
    if($('image-mode').value==='replace'&&!$('image-check').checked)return feedback($('image-feedback'),'差し替え時は枠位置の確認が必要です',1);
    const fd=new FormData();fd.append('name',$('image-name').value||f.name);fd.append('image',f);
    try{const r=await fetch('/api/maps',{method:'POST',body:fd});if(!r.ok)throw new Error(r.status);S.maps=await api('maps');feedback($('image-feedback'),$('image-mode').value==='add'?'地図を追加しました（俯瞰図の選択肢に出ます）':'拠点画像の差し替えは現在サーバー未対応です。新しい地図として追加しました');renderSettings()}catch(e){feedback($('image-feedback'),'失敗しました: '+e.message,1)}};
  $('member-form').onsubmit=async ev=>{ev.preventDefault();const f=ev.target;await api('members',{body:{name:f.memberName.value}});S.members=await api('members');f.reset();renderPerson();renderSettings()};
  window.addEventListener('hashchange',route);
  renderAll();route()}
boot().catch(e=>{document.body.insertAdjacentHTML('beforeend','<p style="padding:2rem;color:#8b241b">読み込みに失敗しました: '+e.message+'</p>')})
