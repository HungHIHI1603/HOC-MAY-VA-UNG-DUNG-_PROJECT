const map=L.map('map').setView([10.7769,106.7009],12);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap'}).addTo(map);
let origin=null,destination=null,routes=[],selectedRoute=null,incidents=[],routeLayers=[],incidentLayers=[],placing=false,picking=null,history=[],endpointLayers=[];
const $=id=>document.getElementById(id);
function toast(msg){const t=$('toast');t.textContent=msg;t.style.display='block';clearTimeout(toast.timer);toast.timer=setTimeout(()=>t.style.display='none',4500)}
function safeText(v){return String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
async function api(url,body){const r=await fetch(url,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{});const d=await r.json();if(!r.ok)throw new Error(d.error||'Yêu cầu thất bại');return d}
async function lookup(which){
 const input=$(which==='origin'?'originText':'destText'),box=$(which==='origin'?'originResults':'destResults'),btn=$(which==='origin'?'searchOrigin':'searchDest');
 const q=input.value.trim();if(!q){toast('Nhập địa điểm trước khi tìm.');return}
 btn.disabled=true;box.style.display='block';box.innerHTML='<div class="empty">Đang tìm địa điểm...</div>';
 try{const rows=await api('/api/geocode?q='+encodeURIComponent(q));if(!rows.length){box.innerHTML='<div class="empty">Không tìm thấy địa điểm.</div>';return}
 box.innerHTML='';rows.forEach(row=>{const b=document.createElement('button');b.textContent=row.name;b.onclick=()=>{input.value=row.name;const p={lat:row.lat,lon:row.lon,name:row.name};if(which==='origin')origin=p;else destination=p;box.style.display='none';drawEndpoints();map.setView([p.lat,p.lon],14);toast('Đã chọn '+(which==='origin'?'điểm đi':'điểm đến'));};box.appendChild(b)});}
 catch(e){box.innerHTML='<div class="empty">'+safeText(e.message)+'</div>'}finally{btn.disabled=false}
}
$('searchOrigin').onclick=()=>lookup('origin');$('searchDest').onclick=()=>lookup('dest');$('pickOrigin').onclick=()=>setPick('origin');$('pickDest').onclick=()=>setPick('destination');
$('originText').addEventListener('keydown',e=>{if(e.key==='Enter')lookup('origin')});$('destText').addEventListener('keydown',e=>{if(e.key==='Enter')lookup('dest')});
function clearRoutes(){routeLayers.forEach(x=>map.removeLayer(x));routeLayers=[]}
function drawEndpoints(){endpointLayers.forEach(x=>map.removeLayer(x));endpointLayers=[];if(origin)endpointLayers.push(L.marker([origin.lat,origin.lon]).addTo(map).bindPopup('Điểm A'));if(destination)endpointLayers.push(L.marker([destination.lat,destination.lon]).addTo(map).bindPopup('Điểm B'))}
function setPick(which){picking=which;placing=false;$('pickOrigin').classList.toggle('active',which==='origin');$('pickDest').classList.toggle('active',which==='destination');$('placeIncident').textContent='ĐẶT SỰ CỐ TRÊN BẢN ĐỒ';map.getContainer().classList.add('pick-mode');toast(which==='origin'?'Bấm lên bản đồ để đặt điểm A.':'Bấm lên bản đồ để đặt điểm B.')}
function drawRoutes(ranked,selectedId){clearRoutes();ranked.forEach((r,i)=>{const selected=r.id===selectedId;const coords=r.geometry.coordinates.map(p=>[p[1],p[0]]);const layer=L.polyline(coords,{color:selected?'#258cff':'#8796aa',weight:selected?7:4,opacity:selected?0.95:0.62}).addTo(map);layer.on('click',()=>selectRoute(r.id));layer.bindPopup(`<b>Tuyến ${i+1}</b><br>${r.distance_km} km · ${r.effective_min} phút`);routeLayers.push(layer)});const bounds=L.featureGroup(routeLayers).getBounds();if(bounds.isValid())map.fitBounds(bounds.pad(.15))}
function renderCards(ranked,selectedId){$('routeCards').innerHTML='';ranked.forEach((r,i)=>{const el=document.createElement('div');el.className='route-card'+(r.id===selectedId?' active':'');el.innerHTML=`<div class="route-head"><span>${i===0?'★ ':' '}Tuyến ${i+1}</span><span>${r.effective_min} phút</span></div><div class="route-meta">${r.distance_km} km · Thời gian gốc ${r.base_min} phút</div>${r.delay_min?`<div class="route-delay">+${r.delay_min} phút do ${r.affected.length} sự cố</div>`:'<div class="route-meta">Chưa bị ảnh hưởng bởi sự cố mô phỏng</div>'}`;el.onclick=()=>selectRoute(r.id);$('routeCards').appendChild(el)});history.push({time:new Date().toLocaleTimeString(),selected:selectedId,minutes:ranked.find(x=>x.id===selectedId)?.effective_min});}
function selectRoute(id){selectedRoute=id;const ranked=window.lastRanked||routes.map(r=>({...r,base_min:r.duration_min,effective_min:r.duration_min,delay_min:0,affected:[]}));drawRoutes(ranked,id);renderCards(ranked,id)}
async function findRoute(){
 if(!origin){await lookup('origin');if(!origin)return}if(!destination){await lookup('dest');if(!destination)return}
 $('findRoute').disabled=true;toast('Đang lấy các tuyến đường...');
 try{const d=await api('/api/route',{start:origin,end:destination,profile:$('profile').value});routes=d.routes;const ranked=routes.map(r=>({...r,base_min:r.duration_min,effective_min:r.duration_min,delay_min:0,affected:[]}));window.lastRanked=ranked;selectedRoute=ranked[0].id;drawRoutes(ranked,selectedRoute);renderCards(ranked,selectedRoute);toast(`Tìm thấy ${routes.length} tuyến. Thêm sự cố rồi bấm TÌM ĐƯỜNG MỚI để mô phỏng.`)}
 catch(e){toast(e.message)}finally{$('findRoute').disabled=false}
}
$('findRoute').onclick=findRoute;
function renderIncidents(){incidentLayers.forEach(x=>map.removeLayer(x));incidentLayers=[];$('incidentList').innerHTML='';if(!incidents.length){$('incidentList').innerHTML='<div class="empty">Chưa có sự cố mô phỏng.</div>';return}
 incidents.forEach((inc,i)=>{const names={traffic:'Kẹt xe',accident:'Tai nạn',construction:'Thi công'};const colors={traffic:'#f2a93b',accident:'#ef5360',construction:'#a78bfa'};const marker=L.circleMarker([inc.lat,inc.lon],{radius:8,color:'#fff',weight:2,fillColor:colors[inc.type],fillOpacity:1}).addTo(map).bindPopup(`<b>${names[inc.type]}</b><br>Mức độ: ${['','Nhẹ','Trung bình','Nghiêm trọng'][inc.severity]}`);const circle=L.circle([inc.lat,inc.lon],{radius:inc.radius_km*1000,color:colors[inc.type],fillColor:colors[inc.type],fillOpacity:.12,weight:1}).addTo(map);incidentLayers.push(marker,circle);const row=document.createElement('div');row.className='incident-item';row.innerHTML=`<span>${names[inc.type]} · Mức ${inc.severity} · ${inc.radius_km} km</span><button title="Xóa sự cố">×</button>`;row.querySelector('button').onclick=()=>{incidents=incidents.filter(x=>x.id!==inc.id);renderIncidents();toast('Đã xóa sự cố. Nhấn TÌM ĐƯỜNG MỚI để cập nhật tuyến.');};$('incidentList').appendChild(row)})}
function addIncident(lat,lon){const inc={id:Date.now()+Math.random(),lat,lon,type:$('incidentType').value,severity:Number($('severity').value),radius_km:Number($('radius').value)};incidents.push(inc);renderIncidents();toast('Đã thêm sự cố mô phỏng. Tuyến chưa thay đổi.')}
$('placeIncident').onclick=()=>{picking=null;$('pickOrigin').classList.remove('active');$('pickDest').classList.remove('active');map.getContainer().classList.remove('pick-mode');placing=!placing;$('placeIncident').textContent=placing?'ĐANG CHỌN ĐIỂM... (BẤM ĐỂ HỦY)':'ĐẶT SỰ CỐ TRÊN BẢN ĐỒ';toast(placing?'Bấm lên bản đồ để đặt sự cố.':'Đã hủy chế độ đặt sự cố.')};
map.on('click',e=>{
 if(picking){const p={lat:e.latlng.lat,lon:e.latlng.lng,name:`Điểm đã chọn (${e.latlng.lat.toFixed(5)}, ${e.latlng.lng.toFixed(5)})`};if(picking==='origin'){origin=p;$('originText').value=p.name}else{destination=p;$('destText').value=p.name}picking=null;$('pickOrigin').classList.remove('active');$('pickDest').classList.remove('active');map.getContainer().classList.remove('pick-mode');drawEndpoints();toast('Đã ghim điểm lên bản đồ.');return}
 if(placing){addIncident(e.latlng.lat,e.latlng.lng);placing=false;$('placeIncident').textContent='ĐẶT SỰ CỐ TRÊN BẢN ĐỒ'}
});
$('recalculate').onclick=async()=>{
 if(!origin||!destination){toast('Hãy chọn điểm A và B trước.');return}
 if(!incidents.length){toast('Bạn chưa đặt sự cố nào. Hãy thêm một sự cố trước.');return}
 $('recalculate').disabled=true;toast('Đang tạo các tuyến đường vòng tránh khu vực sự cố...');
 try{const d=await api('/api/reroute',{start:origin,end:destination,incidents,profile:$('profile').value});window.lastRanked=d.ranked;routes=d.ranked.map(r=>({id:r.id,distance_km:r.distance_km,duration_min:r.base_min,geometry:r.geometry}));selectedRoute=d.selected_id;drawRoutes(d.ranked,selectedRoute);renderCards(d.ranked,selectedRoute);const best=d.ranked[0];toast(`Đã tạo ${d.candidates} phương án đường. Tuyến tốt nhất: ${best.distance_km} km · ${best.effective_min} phút.`)}
 catch(e){toast(e.message)}finally{$('recalculate').disabled=false}
};
