/* XARÃO Editorial System: navegação, ficha, cronologia e filtro. Lógica do Benjamin, consolidada. */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const caps=$$('.v'),ids=caps.map(c=>c.id),links=$$('.menu a'),menu=$('.menu'),btMenu=$('.bar .abre-menu'),bar=$('.bar'),titulo=document.title;
history.scrollRestoration='manual';

/* posição de leitura guardada por capítulo, inclusive ao recarregar */
const CH='xes:'+location.pathname;let pos={},atual=null,clique=false,destino=null;
try{pos=JSON.parse(sessionStorage.getItem(CH))||{}}catch(_){}
const guarda=()=>{try{sessionStorage.setItem(CH,JSON.stringify(pos))}catch(_){}};
addEventListener('pagehide',guarda);
const desce=()=>bar.classList.toggle('desce',scrollY>innerHeight*.85);
addEventListener('scroll',()=>{if(atual!==null)pos[atual]=scrollY;desce()},{passive:true});

function abre(){
 let h=location.hash.slice(1);if(!ids.includes(h))h=ids[0];
 const mudou=h!==atual;fechaMenu(false);
 if(mudou){
  const primeira=atual===null;atual=null;
  caps.forEach(c=>c.classList.toggle('on',c.id===h));
  document.documentElement.classList.toggle('casa',h===ids[0]);
  let l=null;links.forEach(a=>{if(a.hash==='#'+h){a.setAttribute('aria-current','page');l=a}else a.removeAttribute('aria-current')});
  const nome=a=>$('span',a).textContent,n=ids.indexOf(h);
  $('.onde').innerHTML=n&&l?$('b',l).outerHTML+nome(l):'Relatório final';
  const ant=$('.vai .ant'),prox=$('.vai .prox');
  ant.textContent=n?'← Anterior':'';if(n)ant.hash=ids[n-1];
  const s=links.find(a=>a.hash==='#'+ids[n+1]);prox.textContent=s?'Próximo: '+nome(s)+' →':'';if(s)prox.hash=s.hash;
  document.title=n&&l?nome(l)+' · '+document.body.dataset.cliente+' · XARÃO':titulo;
  const y=clique?0:(pos[h]||0);
  if(!primeira&&h!==ids[0]){const t=$('#'+h+' h2');if(t)t.focus({preventScroll:true})}
  scrollTo(0,y);atual=h;
 }else if(clique)scrollTo(0,0);
 clique=false;desce();
 if(destino){const t=document.getElementById(destino);destino=null;if(t)requestAnimationFrame(()=>{scrollTo(0,t.getBoundingClientRect().top+scrollY-bar.offsetHeight-24);const f=$('h2',t);if(f){f.tabIndex=-1;f.focus({preventScroll:true})}})}
}
addEventListener('hashchange',abre);
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;clique=true;destino=a.dataset.ir||null;if(a.hash.slice(1)===(atual||''))setTimeout(abre)});

/* menu */
let origem=null;
function fechaMenu(foco){if(!menu.classList.contains('aberto'))return;menu.classList.remove('aberto');bar.classList.remove('aberta');$('main').inert=false;btMenu.setAttribute('aria-expanded','false');btMenu.textContent='Índice';document.body.classList.remove('para');if(foco)(origem||btMenu).focus({preventScroll:true})}
function abreMenu(b){origem=b;menu.classList.add('aberto');bar.classList.add('aberta');$('main').inert=true;btMenu.setAttribute('aria-expanded','true');btMenu.textContent='Fechar ✕';document.body.classList.add('para');menu.scrollTop=0;btMenu.focus({preventScroll:true})}
btMenu.onclick=()=>menu.classList.contains('aberto')?fechaMenu(true):abreMenu(btMenu);
$$('[data-indice]').forEach(b=>b.onclick=()=>abreMenu(b));

/* ficha */
const fx=$('#ficha'),fc=$('article',fx),conta=$('header p',fx),passa=$$('[data-passo]',fx),M=JSON.parse($('#materias').textContent),ordem=Object.keys(M);let qual=null;
const esc=s=>{const d=document.createElement('i');d.textContent=s;return d.innerHTML};
function mostra(k){qual=k;const m=M[k];
 if(m){const n=ordem.indexOf(k);conta.textContent=(n+1)+' de '+ordem.length;
  fc.innerHTML='<p class="src">'+esc(m.v)+'<span>'+esc(m.d)+'</span></p><h2 tabindex="-1">'+esc(m.t)+'</h2>'+(m.p?'<div class="tx"><p>'+esc(m.p)+'</p></div>':'')+(m.a?'<div class="tx bast"><p><span class="dt">O caminho</span>'+esc(m.a)+'</p></div>':'')+(m.u?'<a class="lk" href="'+esc(m.u)+'" target="_blank" rel="noopener">Ler no site do veículo</a><button type="button" class="lk" data-copia="'+esc(m.u)+'">Copiar o link</button>':'')+m.i.map(i=>'<figure><a href="'+i[0]+'" target="_blank" rel="noopener"><img src="'+i[0]+'" width="'+i[1]+'" height="'+i[2]+'" alt="'+esc(i[3])+'"></a><a class="lk" href="'+i[0]+'" target="_blank" rel="noopener">Abrir em tamanho real</a></figure>').join('');
 }else{conta.textContent='';fc.replaceChildren($('#'+k).content.cloneNode(true))}
 passa.forEach(b=>b.hidden=!m);fx.scrollTop=0;const t=$('h2',fc);if(t){t.tabIndex=-1;fx.setAttribute('aria-label',t.textContent)}}
function abreFicha(k){mostra(k);if(!fx.open){fx.showModal();document.body.classList.add('para');history.pushState({ficha:k},'')}const t=$('h2',fc);if(t)t.focus({preventScroll:true})}
const recolhe=()=>{if(fx.open){fx.close();document.body.classList.remove('para')}};
let saindo=false;const fechaFicha=()=>{if(saindo)return;if(history.state&&history.state.ficha){saindo=true;history.back()}else recolhe()};
addEventListener('popstate',()=>{saindo=false;if(history.state&&history.state.ficha){if(!fx.open){mostra(history.state.ficha);fx.showModal();document.body.classList.add('para')}}else recolhe()});
fx.addEventListener('cancel',e=>{e.preventDefault();fechaFicha()});
fx.addEventListener('click',e=>{if(e.target===fx||e.target.closest('[data-fecha]'))return fechaFicha();const b=e.target.closest('[data-passo]');if(b)passo(+b.dataset.passo)});
function passo(d){const n=ordem.indexOf(qual);if(n<0)return;const k=ordem[(n+d+ordem.length)%ordem.length];mostra(k);history.replaceState({ficha:k},'');if(!fx.contains(document.activeElement)){const h=fx.querySelector('[data-fecha]');h&&h.focus({preventScroll:true})}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-ficha]');if(b&&!e.metaKey&&!e.ctrlKey){e.preventDefault();abreFicha(b.dataset.ficha)}});

/* cronologia */
$$('.crono').forEach(c=>{const t=$$('[role=tab]',c),p=$$('[role=tabpanel]',c);
 const vai=(n,foco)=>{t.forEach((b,i)=>{b.setAttribute('aria-selected',i===n);b.tabIndex=i===n?0:-1;p[i].hidden=i!==n});const f=t[n].parentNode;f.scrollLeft=t[n].offsetLeft-f.offsetLeft-(f.clientWidth-t[n].offsetWidth)/2;if(foco)t[n].focus({preventScroll:true})};
 t.forEach((b,i)=>b.onclick=()=>vai(i));
 t[0].parentNode.addEventListener('keydown',e=>{const n=t.indexOf(document.activeElement),d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d&&n>=0){e.preventDefault();e.stopPropagation();vai((n+d+t.length)%t.length,true)}if(n>=0&&(e.key==='Home'||e.key==='End')){e.preventDefault();vai(e.key==='Home'?0:t.length-1,true)}});
 $$('[data-periodo]',c).forEach(b=>b.onclick=()=>{vai(+b.dataset.periodo,true);scrollTo(0,t[0].getBoundingClientRect().top+scrollY-bar.offsetHeight-20)});
 vai(0)});

/* filtro da clipagem */
$$('.filtro').forEach(f=>{const s={ano:'',tipo:''},alvo=document.getElementById(f.dataset.alvo);
 f.onclick=e=>{const b=e.target.closest('button');if(!b)return;s[b.dataset.g]=b.dataset.q;$$('[data-g="'+b.dataset.g+'"]',f).forEach(x=>x.setAttribute('aria-pressed',x===b));
  $$('.mes',alvo).forEach(m=>{let n=0;$$('li',m).forEach(l=>{const ok=!s.tipo||l.dataset.tipo.split(' ').includes(s.tipo);l.hidden=!ok;n+=ok});m.hidden=!n||(!!s.ano&&m.dataset.ano!==s.ano)});
  $$('[data-parte]',alvo).forEach(p=>p.hidden=!!s.ano&&p.dataset.parte!==s.ano||(p.classList.contains('so-tudo')&&!!s.tipo));
  const y=alvo.getBoundingClientRect().top+scrollY-bar.offsetHeight-f.offsetHeight-10;if(scrollY>y)scrollTo(0,y)};const i=$('[data-inicial]',f);if(i)i.click()});

/* impressão: carrega o que ainda não apareceu na tela */
addEventListener('beforeprint',()=>$$('img[loading=lazy]').forEach(i=>i.loading='eager'));

/* setas do teclado passam de capítulo; dentro da ficha, de matéria */
addEventListener('keydown',e=>{if(e.defaultPrevented||e.metaKey||e.ctrlKey||e.altKey)return;const d={ArrowRight:1,ArrowLeft:-1}[e.key];
 if(fx.open){if(d)passo(d);return}
 if(e.key==='Escape')return fechaMenu(true);
 if(!d||menu.classList.contains('aberto')||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName))return;
 const n=ids.indexOf(atual)+d;if(n>=0&&n<ids.length){clique=true;location.hash=ids[n]}});
/* recarregar com a ficha aberta: começa com ela fechada */
if(history.state&&history.state.ficha)history.replaceState(null,'');
$('.pular').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();const t=$('#'+atual+' :is(h1,h2)');t.tabIndex=-1;t.focus()});
abre();
})();

addEventListener('keydown',async e=>{if(!(e.ctrlKey||e.metaKey)||e.key.toLowerCase()!=='p')return;e.preventDefault();const l=[...document.querySelectorAll('img[loading=lazy]')];l.forEach(i=>i.loading='eager');await Promise.all(l.map(i=>i.decode().catch(()=>{})));print()});

document.addEventListener('click',async e=>{const b=e.target.closest('[data-copia]');if(!b)return;try{await navigator.clipboard.writeText(b.dataset.copia);b.textContent='Link copiado'}catch(_){prompt('Copie o link:',b.dataset.copia)}setTimeout(()=>b.textContent='Copiar o link',1800)});
