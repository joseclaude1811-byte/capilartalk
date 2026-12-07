{
/* Enlace "Configurar cookies": reabre el mensaje de consentimiento del CMP de Google (Privacidad y mensajes de AdSense). */
const b=document.getElementById('cookieprefs');
if(b)b.addEventListener('click',()=>{
  window.googlefc=window.googlefc||{};window.googlefc.callbackQueue=window.googlefc.callbackQueue||[];
  if(window.googlefc.showRevocationMessage){window.googlefc.showRevocationMessage()}
  else{window.googlefc.callbackQueue.push({'CONSENT_DATA_READY':()=>window.googlefc.showRevocationMessage()});
    b.textContent='El gestor de cookies se activará cuando la web esté publicada con AdSense';}
});
/* Formulario de contacto: en la vista previa no se envía; publicado en Netlify se envía de verdad. */
const f=document.getElementById('cform');
if(f){let embedded=false;try{embedded=window.top!==window}catch(e){embedded=true}
  if(embedded||location.protocol==='file:')f.addEventListener('submit',e=>{e.preventDefault();document.getElementById('cmsg').textContent='Vista previa: el formulario se activará al publicar la web.'});}
}
{for(const t of document.querySelectorAll('table.stack')){const h=[...t.querySelectorAll('thead th')].map(x=>x.textContent);for(const r of t.querySelectorAll('tbody tr'))[...r.cells].forEach((c,i)=>c.dataset.l=h[i]||'')}}
