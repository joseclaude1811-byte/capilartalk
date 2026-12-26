{
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const remchips=document.getElementById('remchips');
const setFilter=f=>{
 for(const b of remchips.querySelectorAll('.chip'))b.setAttribute('aria-pressed',b.dataset.f===f);
 for(const r of document.querySelectorAll('.rem'))r.classList.toggle('hide',f!=='all'&&!r.dataset.p.split(' ').includes(f));
};
remchips.addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)setFilter(b.dataset.f)});

const $=id=>document.getElementById(id);
const plan=()=>{
 const sc=$('scalp').value,h=$('hair').value,dye=$('dye').checked,heat=$('heat').checked,sport=$('sport').checked;
 const fq={graso:['Cada 1–2 días','o a diario si lo necesitas, con champú suave'],normal:['2–3 veces','por semana'],seco:['1–2 veces','por semana, con agua templada']}[sc];
 if(sport&&sc!=='graso')fq[1]+='; los días de deporte, solo aclarado con agua o un lavado suave';
 const st=[];
 st.push({graso:'Champú suave o equilibrante, concentrado en el cuero cabelludo. Dos aplicaciones si queda grasa.',normal:'Champú suave en el cuero cabelludo; la espuma que cae limpia el resto.',seco:'Champú sin sulfatos o crema limpiadora, solo en el cuero cabelludo.'}[sc]);
 st.push({liso:'Acondicionador ligero solo de medios a puntas, 2 minutos, y aclarado a fondo.',ondulado:'Acondicionador de medios a puntas; desenreda con los dedos o peine de púas anchas.',rizado:'Mucho acondicionador y desenredado en la ducha con peine de púas anchas. Prueba un co-wash entre lavados.'}[h]);
 if(dye||sc==='seco'||h==='rizado')st.push('Mascarilla nutritiva o reparadora una vez por semana, de 5 a 10 minutos.');
 st.push({liso:'Seca presionando con toalla de microfibra, sin frotar.',ondulado:'Seca con camiseta de algodón o microfibra y una crema ligera para definir sin frizz.',rizado:'Crema de peinado o leave-in sobre el pelo empapado y secado al aire o con difusor.'}[h]);
 if(heat)st.push('Protector térmico siempre y plancha a 185 °C como máximo; deja al menos un día por semana sin calor.');
 if(dye)st.push('Champú para color y protección solar en verano; deja al menos 6 semanas entre decoloraciones.');
 if(sc==='graso')st.push('Lava cepillos y cambia la funda de almohada cada semana; evita tocarte el pelo durante el día.');
 if(sc==='seco')st.push('Antes del lavado, unas gotas de aceite ligero en el cuero cabelludo durante 20 minutos.');
 if(h==='rizado')st.push('Duerme con funda de satén o un pañuelo para conservar el rizo.');
 $('ptitle').textContent='Rutina para cuero cabelludo '+sc+' y pelo '+(h==='rizado'?'rizado':h);
 $('pfreq').textContent=fq[0];$('pfreqtxt').textContent=fq[1];
 $('psteps').innerHTML=st.map(s=>`<li>${esc(s)}</li>`).join('');
};
for(const id of ['scalp','hair','dye','heat','sport'])$(id).addEventListener('change',plan);
plan();
const fats=document.getElementById('fats');let s=7,out='';
const rnd=()=>(s=s*16807%2147483647)/2147483647;
for(let i=0;i<26;i++){const x=rnd()*640,y=392+rnd()*72,r=12+rnd()*12;out+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="url(#fat)" stroke="#e7c27a" stroke-width="1.5"/>`}
fats.innerHTML=out;
}
