
{
const P=[
 {id:'caida',n:'Caída del cabello',ico:'M14 40c4-10 4-20 0-30M26 42c3-9 2-18-2-26M38 44c-2-8 0-14 4-18',
  s:'Más pelos en la almohada, el cepillo o la ducha; la raya se ensancha o clarean entradas y coronilla.',
  c:'Efluvio telógeno (estrés, fiebre, parto, dietas), alopecia androgenética (genética y hormonas), alopecia areata (autoinmune), falta de hierro o problemas de tiroides.',
  a:'Dieta con suficiente proteína y hierro, manejo del estrés, peinados que no tiren. En alopecia androgenética, minoxidil y otros tratamientos médicos.',
  d:'Caída más de 3 meses, calvas redondas o clareo progresivo.'},
 {id:'caspa',n:'Caspa',ico:'M12 16h4M24 12h4M34 20h4M16 28h4M30 32h4M22 40h4',
  s:'Escamas blancas o amarillentas que caen sobre la ropa, a menudo con picor.',
  c:'Dermatitis seborreica leve, en la que influye la levadura Malassezia que vive en la piel grasa. Empeora con frío, estrés y lavados poco frecuentes.',
  a:'Champú anticaspa con ketoconazol, piritiona de zinc o sulfuro de selenio, dejándolo actuar 3 a 5 minutos. Alternar si deja de funcionar.',
  d:'Placas rojas gruesas, costras o sin mejoría en 4 semanas.'},
 {id:'graso',n:'Cuero cabelludo graso',ico:'M24 10c6 9 10 15 10 21a10 10 0 0 1-20 0c0-6 4-12 10-21z',
  s:'Raíz brillante y pelo apelmazado a las pocas horas o al día siguiente del lavado.',
  c:'Glándulas sebáceas muy activas por genética y hormonas. Tocarse mucho el pelo, el sudor y los acondicionadores en la raíz lo agravan.',
  a:'Lavar con la frecuencia que necesites con champú suave, acondicionador solo de medios a puntas y lavar cepillos y fundas a menudo.',
  d:'Si se acompaña de descamación y rojez persistentes.'},
 {id:'seco',n:'Cuero cabelludo seco',ico:'M10 24h28M14 16l20 16M14 32l20-16',
  s:'Tirantez, picor leve y escamas finas y blancas, sin grasa.',
  c:'Clima frío y seco, agua muy caliente, champús agresivos, lavados excesivos o dermatitis atópica.',
  a:'Agua templada, champú suave sin sulfatos, menos lavados por semana y un aceite o sérum ligero en el cuero cabelludo antes del lavado.',
  d:'Si hay eccema, grietas o picor que no deja dormir.'},
 {id:'rotura',n:'Puntas abiertas y rotura',ico:'M24 42V22l-8-12M24 22l8-12',
  s:'Pelo áspero, con frizz, que se parte a media melena o se abre en las puntas.',
  c:'Calor de planchas y secadores, decoloración y tintes, cepillado en mojado con fuerza, sol y cloro.',
  a:'Protector térmico, menos temperatura, peine de púas anchas en mojado, mascarillas y aceite antes del lavado. Cortar las puntas abiertas: no se pueden “sellar”.',
  d:'Rotura con caída desde la raíz merece revisión.'},
 {id:'picor',n:'Picor en el cuero cabelludo',ico:'M14 14l6 6M28 12l-4 8M34 26l-8 2M16 34l6-4',
  s:'Ganas de rascarse, a veces con rojez o pequeños granitos.',
  c:'Caspa, piel seca, reacción a tintes o productos nuevos, piojos, psoriasis o foliculitis.',
  a:'Aclarar bien el champú, retirar productos nuevos, champú anticaspa si hay escamas y revisar si hay liendres.',
  d:'Granos con pus, heridas, placas o picor tras un tinte con hinchazón.'}
];
const R=[
 {n:'Champú anticaspa de farmacia',p:['caspa','picor'],e:3,u:'Ketoconazol 1–2 %, piritiona de zinc o sulfuro de selenio. Masajea en el cuero cabelludo y déjalo 3 a 5 minutos, 2 o 3 veces por semana.',k:'El sulfuro de selenio puede decolorar pelo teñido o canoso.',f:'Tratamiento de primera línea en dermatitis seborreica según guías dermatológicas. No es casero, pero es lo que mejor funciona.'},
 {n:'Champú con aceite de árbol de té',p:['caspa','graso'],e:2,u:'Champú con aceite de árbol de té al 5 %, a diario durante 4 semanas. Si lo preparas tú, unas gotas en tu champú, nunca el aceite puro.',k:'Puede irritar y dar alergia de contacto. Prueba antes en la piel.',f:'Satchell et al., 2002: ensayo con 126 personas, mejoría frente a placebo.'},
 {n:'Aceite de coco antes del lavado',p:['rotura','seco'],e:2,u:'Aplica una pequeña cantidad en medios y puntas 20 a 30 minutos antes de lavar.',k:'Evítalo en la raíz si tienes el cuero cabelludo graso o con caspa.',f:'Rele y Mohile, 2003: reduce la pérdida de proteína del pelo en laboratorio.'},
 {n:'Aceite de romero',p:['caida'],e:1,u:'Unas gotas de aceite esencial de romero diluidas en un aceite portador (2 a 3 gotas por cucharada), masaje en el cuero cabelludo y lavado al cabo de unas horas.',k:'Nunca puro. Puede irritar. Evitar en embarazo sin consultar.',f:'Panahi et al., 2015: ensayo pequeño, resultado similar a minoxidil 2 % a los 6 meses.'},
 {n:'Masaje del cuero cabelludo',p:['caida','seco'],e:1,u:'Unos 4 minutos al día con las yemas de los dedos, con movimientos circulares y presión suave.',k:'Sin uñas ni fuerza excesiva si hay caída activa o heridas.',f:'Koyama et al., 2016: aumento del grosor del pelo en un estudio con 9 hombres.'},
 {n:'Aloe vera',p:['picor','seco','caspa'],e:1,u:'Gel puro de aloe en el cuero cabelludo 20 minutos antes del lavado, una o dos veces por semana.',k:'Comprueba que no lleve alcohol ni perfume. Retíralo si pica más.',f:'Vardy et al., 1999: mejoría de la descamación en dermatitis seborreica en un estudio pequeño.'},
 {n:'Zumo de cebolla',p:['caida'],e:1,u:'Zumo de cebolla fresca en las zonas afectadas dos veces al día.',k:'Olor fuerte e irritación frecuente. No sustituye el tratamiento médico de la alopecia areata.',f:'Sharquie y Al-Obaidi, 2002: 38 personas con alopecia areata parcheada.'},
 {n:'Vinagre de manzana diluido',p:['graso','picor'],e:1,u:'Una cucharada en un vaso de agua como último aclarado, una vez por semana.',k:'Sin diluir puede causar quemaduras químicas. Evitar con heridas.',f:'Muy poca evidencia: su uso se basa en bajar el pH del pelo.'},
 {n:'Aclarado final con agua tibia o fría',p:['graso','rotura','seco'],e:1,u:'Lava con agua templada y termina con un aclarado más fresco.',k:'Ninguna relevante.',f:'Evidencia escasa; el agua muy caliente sí reseca y estimula la grasa.'},
 {n:'Mascarilla de aguacate y aceite de oliva',p:['seco','rotura'],e:1,u:'Medio aguacate machacado con una cucharada de aceite de oliva en medios y puntas, 20 minutos, y lavado.',k:'Puede apelmazar el pelo fino.',f:'Solo efecto emoliente cosmético; sin ensayos clínicos.'}
];
const F=[
 ['Hierro','La falta de hierro, aun sin anemia, se asocia a caída difusa, sobre todo en mujeres con reglas abundantes. Legumbres, carne, pescado, espinacas.'],
 ['Proteína','El pelo es casi todo queratina. Dietas muy bajas en proteína favorecen el efluvio. Huevos, lácteos, legumbres, pescado.'],
 ['Zinc','Su déficit se relaciona con caída y pelo frágil. Marisco, frutos secos, semillas, cereales integrales.'],
 ['Vitamina D','Niveles bajos son frecuentes en personas con alopecia. Sol con moderación, pescado azul y huevo.'],
 ['Omega-3','Apoya la salud de la piel y del cuero cabelludo. Pescado azul, nueces, chía y lino.'],
 ['Biotina','Solo ayuda si hay déficit, que es raro. En dosis altas puede alterar análisis de sangre.']
];
const M=[
 [0,'Cortar el pelo lo hace crecer más rápido','El crecimiento ocurre en la raíz. Cortar quita puntas abiertas y lo hace parecer más sano, pero no acelera el folículo.'],
 [0,'Lavarse a diario provoca caída','Los pelos que salen al lavar ya estaban en fase telógena y se iban a caer igualmente.'],
 [1,'El estrés puede hacer caer el pelo','Un estrés intenso puede llevar muchos folículos a la fase de reposo y causar caída 2 o 3 meses después.'],
 [0,'Llevar gorra produce calvicie','No, salvo que apriete y tire mucho del pelo. La calvicie común depende sobre todo de genética y hormonas.'],
 [0,'Si arrancas una cana salen más','Del mismo folículo vuelve a salir un solo pelo. Pero arrancarlos repetidamente puede dañar el folículo.'],
 [1,'Las coletas muy tirantes pueden causar calvas','La tracción repetida provoca alopecia por tracción, sobre todo en sienes y frente. Alterna peinados y afloja.']
];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LK={'caida':'caida-del-cabello-causas','caspa':'caspa-dermatitis-seborreica','graso':'cuero-cabelludo-graso','seco':'cuero-cabelludo-seco','rotura':'puntas-abiertas-pelo-quebradizo','picor':'cuero-cabelludo-seco'};
const nameOf=id=>P.find(p=>p.id===id).n;
document.getElementById('probs').innerHTML=P.map(p=>`<article class="prob" id="p-${p.id}"><div class="ico"><svg width="34" height="34" viewBox="0 0 48 48" aria-hidden="true"><path d="${p.ico}" stroke="#4a2a1f" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><h3>${esc(p.n)}</h3><dl><div><dt>Cómo se nota</dt><dd>${esc(p.s)}</dd></div><div><dt>Causas habituales</dt><dd>${esc(p.c)}</dd></div><div><dt>Qué ayuda</dt><dd>${esc(p.a)}</dd></div></dl><div class="doc"><b>Consulta si:</b> ${esc(p.d)}</div><a class="more" href="${LK[p.id]}.html">Leer la guía completa</a></article>`).join('');
document.getElementById('probchips').innerHTML=P.map(p=>`<a class="chip" style="display:inline-flex;align-items:center;text-decoration:none" href="#p-${p.id}">${esc(p.n)}</a>`).join('');
const remchips=document.getElementById('remchips');
remchips.innerHTML=`<button class="chip" type="button" data-f="all" aria-pressed="true">Todos</button>`+P.map(p=>`<button class="chip" type="button" data-f="${p.id}" aria-pressed="false">${esc(p.n)}</button>`).join('');
const dots=e=>[1,2,3].map(i=>`<i class="${i<=e?'on':''}"></i>`).join('');
const evName=['','Limitada','Moderada','Buena'];
document.getElementById('rems').innerHTML=R.map(r=>`<article class="rem" data-p="${r.p.join(' ')}"><div class="top"><h3>${esc(r.n)}</h3><span class="ev" aria-label="Evidencia ${evName[r.e]}">${dots(r.e)} ${evName[r.e]}</span></div><div class="tags">${r.p.map(x=>`<span class="tag">${esc(nameOf(x))}</span>`).join('')}</div><p style="margin:0">${esc(r.u)}</p><div class="care"><b>Precaución:</b> ${esc(r.k)}</div><div class="src">${esc(r.f)}</div></article>`).join('');
const setFilter=f=>{
 for(const b of remchips.querySelectorAll('.chip'))b.setAttribute('aria-pressed',b.dataset.f===f);
 for(const r of document.querySelectorAll('.rem'))r.classList.toggle('hide',f!=='all'&&!r.dataset.p.split(' ').includes(f));
};
remchips.addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)setFilter(b.dataset.f)});
document.getElementById('food').innerHTML=F.map(f=>`<div class="nut"><h3>${esc(f[0])}</h3><p>${esc(f[1])}</p></div>`).join('');
document.getElementById('myths').innerHTML=M.map(m=>`<div class="myth"><span class="verdict ${m[0]?'v-r':'v-m'}">${m[0]?'Realidad':'Mito'}</span><h3>${esc(m[1])}</h3><p>${esc(m[2])}</p></div>`).join('');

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
