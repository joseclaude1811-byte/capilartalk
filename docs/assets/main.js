{
/* Enlace "Configurar cookies": reabre el mensaje de consentimiento del CMP de Google (Privacidad y mensajes de AdSense). */
const b=document.getElementById('cookieprefs');
if(b)b.addEventListener('click',()=>{
  window.googlefc=window.googlefc||{};window.googlefc.callbackQueue=window.googlefc.callbackQueue||[];
  if(window.googlefc.showRevocationMessage){window.googlefc.showRevocationMessage()}
  else{window.googlefc.callbackQueue.push({'CONSENT_DATA_READY':()=>window.googlefc.showRevocationMessage()});
    b.textContent='Puedes borrar las cookies desde tu navegador';}
});
/* Calculadora del desencadenante (artículo de efluvio telógeno). Todo ocurre en el navegador. */
const ef=document.getElementById('efdate');
if(ef){const out=document.getElementById('efout'),hoy=new Date();
  const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  const txt=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
  const meses=(d,n)=>{const r=new Date(d.getFullYear(),d.getMonth()-n,1);r.setDate(Math.min(d.getDate(),new Date(r.getFullYear(),r.getMonth()+1,0).getDate()));return r};
  const dias=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()-n);
  ef.max=iso(hoy);
  ef.addEventListener('input',()=>{
    const [y,m,d]=ef.value.split('-').map(Number);
    if(!y||y<1900){out.textContent='Elige una fecha para ver el resultado.';return}
    const f=new Date(y,m-1,d);
    if(f>hoy){out.textContent='La fecha no puede ser posterior a hoy.';return}
    let t=`Repasa lo que ocurrió entre el ${txt(meses(f,4))} y el ${txt(meses(f,2))}: cirugía, parto, dieta estricta, estrés intenso o cambios de medicación. Si tuviste fiebre alta, mira también entre el ${txt(dias(f,42))} y el ${txt(dias(f,14))}.`;
    if(meses(hoy,3)>=f)t+=' Si sigues notando la misma caída, ya han pasado más de tres meses: conviene consultarlo.';
    out.textContent=t;
  });
}
}
{for(const t of document.querySelectorAll('table.stack')){const h=[...t.querySelectorAll('thead th')].map(x=>x.textContent);for(const r of t.querySelectorAll('tbody tr'))[...r.cells].forEach((c,i)=>c.dataset.l=h[i]||'')}}
