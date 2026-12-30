/* XARÃO: o alto das páginas de cliente. Um arquivo só para todas.
   Se não reconhecer a página, não mexe em nada e ela fica como era. */
(function(){
var d=document,R=d.documentElement,S=d.currentScript,W=window,veu=d.getElementById('xa-veu');
function desiste(){veu&&veu.remove()}
try{
var P={libertino:{n:'Libertino',w:.76,c:.8},benjamin:{n:'Benjamin',w:.56,c:.62},tensoled:{n:'TENSOLED',w:.6,c:.68,f:.524,fc:.475},'7200':{n:'HOME 7200',w:.48,c:.62,f:.745,fc:.782}},
 id=S.getAttribute('data-cliente'),C=P[id],$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))},
 sis=!!$('.bar .abre-menu'),main=$('main'),velho=sis?$('.bar'):($('header.top')||$$('body>header').filter(function(h){return h.querySelector('img[alt*="xar" i],svg')})[0]),
 bt=!velho?null:sis?$('.bar .abre-menu'):($('.tix',velho)||$$('a,button',velho).filter(function(e){return/^\s*[☰≡]?\s*Índice\s*$/.test(e.textContent)})[0]||null),casa=sis?$('.v'):($('#home')||$('main>section'));
if(!C||!main||!velho||!casa)return desiste();
if(!bt)bt=$$('a,button').filter(function(e){return/^\s*Índice\s*$/.test(e.textContent)&&!main.contains(e)})[0]||null;
var capa=null,oc=!casa.offsetWidth,oh=casa.hidden;if(oc){casa.hidden=false;casa.style.setProperty('display','block','important')}
$$('div,figure,picture,section,header',casa).some(function(e){if(!e.querySelector('img,svg')||e.querySelector('p,h1,h2'))return false;var b=e.getBoundingClientRect();if(b.width<innerWidth*.94||b.height<innerHeight*.4)return false;capa=e;return true});
if(oc){casa.hidden=oh;casa.style.removeProperty('display')}
capa=capa||$('.hero,.xcov,.cvn,.cvt,.mos',casa);
if(!capa)return desiste();
var antes=velho.getBoundingClientRect().height||76;

var css=d.createElement('style');css.textContent=
':root{--xw:clamp(118px,13.4vw,257px);--xb:clamp(84px,7.4vw,146px);--xh:calc(var(--xw)*.2733);--xg:calc((var(--xb) - var(--xh))/2 + 1px);--xl:20px;--cw:90px}'+
(sis?'.bar{visibility:hidden!important;pointer-events:none!important;box-shadow:none!important}.bar>:not(.menu){visibility:hidden!important}.bar .menu{visibility:visible!important;pointer-events:auto!important}.bar .menu.aberto *{visibility:visible}:root{--bar:var(--xb)!important}.topo{height:var(--xb)!important;visibility:hidden!important}.topo *{visibility:hidden!important}':'header.top{display:none!important}.tabs{display:none!important}')+
'.xa{'+(sis?'position:fixed;left:0;right:0':'position:sticky')+';top:0;z-index:'+(sis?60:19)+';height:var(--xb);background:#fff;box-sizing:border-box;margin:0;padding:0}'+
'.xa a,.xa button,.xa-pe{all:unset;box-sizing:border-box;cursor:pointer;color:#111;font-family:inherit;font-weight:400;font-size:clamp(16px,1.1vw,20px);line-height:1;-webkit-tap-highlight-color:transparent}'+
'.xa .h{position:absolute;left:var(--xl);top:calc(var(--xb) - var(--xg) - var(--xh));width:var(--xw);height:var(--xh)}.xa .h img{display:block;width:100%;height:100%}.xa .h:after{content:"";position:absolute;inset:-14px}'+
'.xa .c{position:absolute;bottom:var(--xg);width:var(--cw);height:auto;left:auto;right:calc(var(--xl) + var(--xi,60px) + clamp(40px,3.6vw,64px));margin:0;max-width:none;visibility:visible}.xa .h,.xa .c{will-change:transform}'+
'.xa .i{position:absolute;right:var(--xl);bottom:var(--xg);line-height:.74;white-space:nowrap}.xa .i:after{content:"";position:absolute;inset:-20px -14px}'+
'.xa-pe{display:none}'+
'@media(min-width:900px){:root{--xb:calc(var(--xw)*.602);--xg:calc(var(--xw)*.2 - 1px)}}'+
'.xa:after{content:"";position:absolute;left:0;right:0;top:100%;height:26px;background:linear-gradient(#fff,rgba(255,255,255,0));pointer-events:none;opacity:var(--xv,0)}'+
'@media(max-width:899px){:root{--xg:calc((var(--xb) - var(--xw)*.2077)/2)}.xa .i{display:none}.xa .c{right:var(--xl)}'+
(id==='benjamin'?'.mos{gap:0!important}.mos img.mwm{top:50%!important;bottom:auto!important;transform:translateY(-50%)!important}':'')+
'.xa-pe{display:block;position:fixed;left:0;right:0;bottom:0;z-index:'+(sis?60:19)+';background:#fff;text-align:center;height:calc(54px + env(safe-area-inset-bottom));padding:18px 0 0;visibility:hidden}'+
'.xa-on .xa-pe,.xa-ab .xa-pe{visibility:visible}body{padding-bottom:calc(54px + env(safe-area-inset-bottom))}'+'.menu{padding-bottom:84px!important}}'+(sis?'.menu{z-index:55!important}':'')+
'.xa a:focus-visible,.xa button:focus-visible{outline:2px solid #111;outline-offset:6px}.xa-pe:focus-visible{outline:2px solid #111;outline-offset:-8px}'+
/* na capa o xarão fica sozinho; o Índice entra quando a pessoa desce */
'html:not(.xa-on):not(.xa-ab) .xa .i{visibility:hidden}'+
'.xa-sem .xa .i,.xa-sem .xa-pe{display:none!important}'+(sis?'':'.xa-sem body{padding-bottom:0!important}')+
'.xa-abrindo .xa,.xa-abrindo .xa-pe{visibility:hidden!important}.xa-abrindo .xa *{visibility:hidden!important}'+
'@media print{.xa,.xa-pe{display:none!important}}';
d.head.appendChild(css);
if(!sis)[velho].concat($$('.tabs')).forEach(function(e){e.style.setProperty('display','none','important')});

var base=S.src.replace(/[^\/]*$/,''),H=d.createElement('div');H.className='xa';H.setAttribute('role','banner');
H.innerHTML='<a class="h" href="#" aria-label="xarão, início"><img alt="" src="'+base+'xarao.png"></a><img class="c" alt="'+C.n+'" src="'+base+id+'.png"><button class="i" type="button">Índice</button>';
main.parentNode.insertBefore(H,main);
var B=d.createElement('button');B.className='xa-pe';B.type='button';B.textContent='Índice';d.body.appendChild(B);
var I=$('.i',H);
I.onclick=B.onclick=function(){bt&&bt.click()};
/* o logo do cliente no alto também volta ao início */
(function(c){c.style.cursor='pointer';c.setAttribute('role','link');c.tabIndex=0;c.alt=C.n+', início';c.onclick=function(){if(+(c.style.opacity||1)>.5)$('.h',H).click()};c.onkeydown=function(e){if(e.key==='Enter')c.onclick()}})($('.c',H));
function indice(){R.classList.toggle('xa-sem',!bt||(id==='7200'&&!!casa.offsetWidth&&getComputedStyle(bt).display==='none'))}
if(sis){var lb=function(){var a=bt.getAttribute('aria-expanded')==='true';I.textContent=B.textContent=a?'Fechar':'Índice';R.classList.toggle('xa-ab',a)};new MutationObserver(lb).observe(bt,{attributes:true,attributeFilter:['aria-expanded']});lb();
 addEventListener('keydown',function(e){if(e.key==='Escape'&&bt.getAttribute('aria-expanded')==='true')bt.click()})}

/* capa: a foto continua de ponta a ponta e termina no pé da tela */
var bloco=$('.cvt',capa)||(capa.matches('.hero,.cvt,.mos')?capa:null);
function ajusta(){var pc=innerWidth>899,h=H.offsetHeight;
 if(sis){if(pc)bloco.style.setProperty('height','calc(100svh - '+h+'px)','important');else bloco.style.removeProperty('height');return}
 if(bloco){var a=bloco.getBoundingClientRect().height;if(a&&(!bloco._a)){bloco._a=1;if(Math.abs(a-(innerHeight-antes))<12)bloco._t=1}if(bloco._t)bloco.style.setProperty('height','calc(100svh - '+h+'px)','important')}
 else if(pc)$$('img',capa).forEach(function(i){i.style.setProperty('max-height','calc(100svh - '+h+'px)','important')});
 else $$('img',capa).forEach(function(i){i.style.removeProperty('max-height')})}

/* o xarão começa na mesma linha do texto */
function mostra(f){var off=!casa.offsetWidth;if(off){var h=casa.hidden;casa.hidden=false;casa.style.setProperty('display','block','important')}f();if(off){casa.hidden=h;casa.style.removeProperty('display')}}
function mede(){mostra(function(){var c=capa.getBoundingClientRect(),l=0;
 $$('p',casa).some(function(p){var b=p.getBoundingClientRect();if(b.width>60&&b.top>=c.bottom-2&&!capa.contains(p)){l=b.left+parseFloat(getComputedStyle(p).paddingLeft);return true}});
 if(!l||l>innerWidth*.4)l=innerWidth<900?18:40;R.style.setProperty('--xl',Math.round(l)+'px')});
 R.style.setProperty('--xi',Math.round(I.offsetWidth||60)+'px');R.style.setProperty('--cw',Math.round($('.h',H).offsetWidth*(innerWidth<900?C.c:C.w))+'px')}

/* onde termina o logo grande da capa */
var logo=$$('img,svg,picture',capa).filter(function(e){var s=getComputedStyle(e);return s.position==='absolute'&&e.offsetParent!==undefined&&(e.classList.contains('logo')||/logo/i.test(e.className.baseVal||e.className||'')||/\.svg/.test(e.src||''))})[0]||
 $$('*',capa).filter(function(e){if(getComputedStyle(e).position!=='absolute')return false;var b=e.getBoundingClientRect(),c=capa.getBoundingClientRect();return c.width&&b.width>c.width*.25&&b.height<c.height*.6&&b.height>10})[0];
function fim(){var c=capa.getBoundingClientRect();
 if(logo){var b=logo.getBoundingClientRect();if(b.height)return b.bottom}
 var f=innerWidth<900?C.fc:C.f,q=$('picture img',capa)||$('img',capa);
 if(f&&q&&q.naturalHeight){var b=q.getBoundingClientRect(),z=Math.max(b.width/q.naturalWidth,b.height/q.naturalHeight)*q.naturalHeight,o=parseFloat((getComputedStyle(q).objectPosition||'50% 50%').split(' ')[1])/100;if(isNaN(o))o=.5;return Math.min(b.bottom,b.top+(b.height-z)*o+z*f)}
 return c.top+c.height*.96}
var calmo=matchMedia('(prefers-reduced-motion: reduce)');
function troca(){var b=H.getBoundingClientRect().bottom,f=casa.offsetWidth?fim():-1e4,on=f<=b;R.classList.toggle('xa-on',on);divide(b,f,on);veste(b)}
/* o xarão fica no meio na capa; o logo grande encosta no alto e o alto se divide: xarão de um lado, cliente do outro */
function divide(b,f,on){var h=$('.h',H),c=$('.c',H);
 var a=logo?logo.getBoundingClientRect().height:0;a=Math.max(36,Math.min(90,a||44));
 var p=calmo.matches?(on?1:0):Math.max(0,Math.min(1,(b-(f-a))/Math.max(84,a*1.9)));
 if(!casa.offsetWidth)p=1;p=p<.5?4*p*p*p:1-Math.pow(2-2*p,3)/2;
 var w=H.clientWidth,xl=parseFloat(getComputedStyle(R).getPropertyValue('--xl'))||18,hw=h.offsetWidth,cw=c.offsetWidth,hx=(w/2-hw/2-xl)*(1-p),xr=innerWidth>899?w-c.offsetLeft-cw:xl,cx=(w/2+cw/2-(w-xr))*(1-p);
 h.style.transform='translate3d('+hx+'px,0,0)';c.style.transform='translate3d('+cx+'px,0,0)';
 c.style.clipPath='inset(-6px 0 -6px '+Math.max(0,Math.min(cw,xl+hx+hw+10-(w-xr-cw+cx)))+'px)';c.style.opacity=p?1:0}
/* o texto some no branco antes de chegar perto do xarão; foto não */
function veste(b){var x=parseFloat(getComputedStyle(R).getPropertyValue('--xl'))+24,e=d.elementsFromPoint?d.elementsFromPoint(x,b+13).filter(function(e){return!H.contains(e)})[0]:null;
 var q=(casa.offsetWidth&&capa.getBoundingClientRect().bottom>b)||(e&&(/^(IMG|VIDEO|PICTURE|FIGURE|CANVAS|svg)$/.test(e.tagName)));if(!q&&e&&e!==d.body&&e!==R){for(var n=e;n&&n!==main&&n!==d.body;n=n.parentElement){var k=getComputedStyle(n).backgroundColor;if(k&&!/rgba\(0, 0, 0, 0\)|transparent|rgb\(255, 255, 255\)/.test(k)){q=true;break}}}
 H.style.setProperty('--xv',q?0:1)}

/* o que gruda no alto passa a grudar embaixo da faixa nova */
function gruda(){if(sis)return;$$('main *').forEach(function(e){if(e._xg)return;var s=getComputedStyle(e);if(s.position==='sticky'){var t=parseFloat(s.top);if(t>1&&t<240){e._xg=1;e.style.setProperty('top',(t+H.offsetHeight-antes)+'px','important')}}})}
function mapa(){if(!d.body.classList.contains('mapa'))return;var s=$('#p-mapeamento');if(s)s.style.height=(innerHeight-H.offsetHeight-(innerWidth<900?54:0))+'px'}
function encosta(){if(!casa.offsetWidth)return;var g=Math.round(capa.getBoundingClientRect().top+scrollY-H.offsetHeight);if(Math.abs(g)>1&&Math.abs(g)<220)capa.style.setProperty('margin-top',(parseFloat(getComputedStyle(capa).marginTop)-g)+'px','important')}
function tudo(){ajusta();encosta();mede();troca();indice()}
tudo();gruda();
addEventListener('scroll',troca,{passive:true});addEventListener('resize',function(){tudo();mapa()});addEventListener('load',tudo);
addEventListener('hashchange',function(){setTimeout(function(){tudo();mapa()},0);setTimeout(function(){tudo();mapa()},120)});setTimeout(mapa,200);
if(d.fonts&&d.fonts.ready)d.fonts.ready.then(tudo);

/* abertura: o xarão da tela de senha diminui e a foto sobe */
if(!veu)return;
if(!casa.offsetWidth||location.hash.length>1||matchMedia('(prefers-reduced-motion: reduce)').matches||!Element.prototype.animate)return desiste();
veu.setAttribute('data-ok','1');R.classList.add('xa-abrindo');
var ims=$$('img',capa).concat([$('.h img',H)]).map(function(i){return i.decode?i.decode().catch(function(){}):0});
/* com data-entrar, nada sobe sozinho: a pessoa clica em Entrar, rola ou desce com o teclado */
function entra(){if(!veu.hasAttribute('data-entrar'))return;return new Promise(function(r){var y0=null,n=['click','wheel','touchstart','touchmove','keydown'];
 function vai(){n.forEach(function(t){removeEventListener(t,ouve,{passive:false,capture:true})});r()}
 function ouve(e){var t=e.type;if(t==='touchstart'){y0=e.touches[0].clientY;return}
  if(t==='keydown'){if(!/^(Enter| |ArrowDown|PageDown)$/.test(e.key))return;e.preventDefault();return vai()}
  if(t==='click'){if(veu.contains(e.target))vai();return}
  e.preventDefault();if(t==='wheel'?e.deltaY>0:(y0!==null&&y0-e.touches[0].clientY>24))vai()}
 n.forEach(function(t){addEventListener(t,ouve,{passive:false,capture:true})})})}
Promise.race([Promise.all(ims),new Promise(function(r){setTimeout(r,2500)})]).then(entra).then(function(){requestAnimationFrame(function(){
 scrollTo(0,0);tudo();
 var g=$('img',veu),a=g.getBoundingClientRect(),z=$('.h',H).getBoundingClientRect(),y=innerHeight-capa.getBoundingClientRect().top,
 para=function(e){e.preventDefault()};['wheel','touchmove'].forEach(function(t){addEventListener(t,para,{passive:false})});
 var o={duration:1250,easing:'cubic-bezier(.45,.05,.12,1)',fill:'both',delay:220};
 var k=main.animate([{transform:'translateY('+y+'px)'},{transform:'none'}],o);
 g.style.transformOrigin='0 0';g.animate([{transform:'none'},{transform:'translate('+(z.left-a.left)+'px,'+(z.top-a.top)+'px) scale('+z.width/a.width+')'}],o);
 veu.style.background='none';
 var fim2=function(){R.classList.remove('xa-abrindo');veu.remove();k.cancel();['wheel','touchmove'].forEach(function(t){removeEventListener(t,para,{passive:false})});troca()};
 k.onfinish=fim2;
})});
}catch(e){R.classList.remove('xa-abrindo');desiste()}
})();
