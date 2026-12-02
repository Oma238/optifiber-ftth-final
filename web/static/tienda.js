const $=id=>document.getElementById(id);
let productos=[], carrito={}, total=0, version=0, enviando=false;
const moneda=n=>'S/ '+Number(n).toFixed(2);
const img=p=>'/static/productos/'+encodeURIComponent(p.imagen)+'.png';
function el(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;}
function boton(text,fn,cls){const b=el('button',text,cls);b.type='button';b.addEventListener('click',fn);return b;}
async function api(path,data){const r=await fetch(path,data===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});const j=await r.json();if(!r.ok)throw Error(j.error||'Error de conexión');return j;}
function mostrar(){const box=$('catalogo');box.replaceChildren();const q=$('buscar').value.toLowerCase(),cat=$('categoria').value;
for(const p of productos.filter(p=>(cat==='Todas'||p.categoria===cat)&&(p.nombre+' '+p.sku+' '+p.descripcion).toLowerCase().includes(q))){
const card=el('article',undefined,'producto'),image=el('img');image.src=img(p);image.alt='Ilustración de '+p.nombre;
const acciones=el('div',undefined,'acciones'),agregar=boton('Agregar al carrito',()=>cambiar(p.sku,1));agregar.disabled=p.stock<1;
acciones.append(boton('Ver detalles',()=>{$('detalle-titulo').textContent=p.nombre;$('detalle-texto').textContent=p.descripcion;$('detalle').showModal();},'secundario'),agregar);
card.append(image,el('h3',p.nombre),el('small',p.sku+' · '+p.stock+' disponibles'),el('div',moneda(p.precio),'precio'),acciones);box.append(card);}
if(!box.children.length)box.append(el('p','No hay productos que coincidan.'));}
async function cambiar(sku,n){if(enviando)return;const p=productos.find(x=>x.sku===sku);const cantidad=(carrito[sku]||0)+n;if(cantidad<1)delete carrito[sku];else if(p&&cantidad<=p.stock)carrito[sku]=cantidad;else{$('mensaje').textContent='Stock insuficiente.';return;}await resumen();}
async function resumen(){const v=++version;const box=$('carrito');box.replaceChildren();$('confirmar').disabled=true;$('cantidad').textContent=Object.values(carrito).reduce((a,b)=>a+b,0);
for(const [sku,c] of Object.entries(carrito)){const p=productos.find(x=>x.sku===sku);const row=el('div',undefined,'linea'),image=el('img');image.src=p?img(p):'/static/productos/generico.png';image.alt='';row.append(image,el('div',(p?p.nombre:sku)+' × '+c),boton('−',()=>cambiar(sku,-1),'secundario'),boton('+',()=>cambiar(sku,1),'secundario'));box.append(row);}
if(!Object.keys(carrito).length){box.append(el('p','Tu carrito está vacío.'));total=0;for(const id of ['subtotal','descuento','total'])$(id).textContent=moneda(0);return;}
try{const c=await api('/api/cotizar',{carrito});if(v!==version)return;total=c.total;for(const id of ['subtotal','descuento','total'])$(id).textContent=moneda(c[id]);$('confirmar').disabled=false;$('mensaje').textContent='';}catch(e){if(v===version)$('mensaje').textContent=e.message;}}
async function cargar(){try{productos=await api('/api/productos');const actual=$('categoria').value;$('categoria').replaceChildren(...['Todas',...new Set(productos.map(p=>p.categoria))].map(c=>el('option',c)));if([...$('categoria').options].some(o=>o.value===actual))$('categoria').value=actual;mostrar();await resumen();}catch(e){$('mensaje').textContent=e.message;}}
$('buscar').addEventListener('input',mostrar);$('categoria').addEventListener('change',mostrar);$('actualizar').addEventListener('click',cargar);$('cerrar').addEventListener('click',()=>$('detalle').close());

function paso(n){
  $('datos').hidden=n!==1;$('pago').hidden=n!==2;$('recibo').hidden=n!==3;
  $('checkout').hidden=n===3;
  $('paso-titulo').textContent=['','Datos del comprador','Método de pago','Confirmación'][n];
  for(let i=1;i<=3;i++)$('p'+i).classList.toggle('activo',i===n);
  $('error-checkout').textContent='';
}
$('confirmar').addEventListener('click',()=>{if(!$('confirmar').disabled){paso(1);$('checkout-modal').showModal();}});
$('ir-pago').addEventListener('click',()=>{if($('checkout').reportValidity()){$('total-pago').textContent=moneda(total);paso(2);}});
$('volver').addEventListener('click',()=>paso(1));
$('cerrar-checkout').addEventListener('click',()=>{if(!enviando)$('checkout-modal').close();});
$('checkout-modal').addEventListener('cancel',e=>{if(enviando)e.preventDefault();});
$('terminar').addEventListener('click',()=>$('checkout-modal').close());
$('checkout').addEventListener('submit',async e=>{
  e.preventDefault();if(enviando||$('pago').hidden)return;
  enviando=true;$('enviar').disabled=true;
  try{
    const datos=Object.fromEntries(new FormData(e.target));
    const p=await api('/api/pedidos',{...datos,carrito,total});
    carrito={};e.target.reset();await cargar();paso(3);
    $('recibo-texto').textContent='Pedido #'+p.id+' · '+moneda(p.total);
    $('recibo-ref').textContent='Referencia: '+p.referencia;
    $('mensaje').textContent='Pedido #'+p.id+' guardado correctamente.';
  }catch(err){await resumen();$('total-pago').textContent=moneda(total);$('error-checkout').textContent=err.message;}
  finally{enviando=false;$('enviar').disabled=false;}
});
cargar();
