const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:405,height:720},deviceScaleFactor:2});
const U='file:///tmp/claude-0/s/932940097882/scratchpad/site/chosen10anos/'+process.argv[2]+'/paginas.html?pdf';
await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(1000);
await p.pdf({path:process.argv[3],width:'405px',height:'720px',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
if(process.argv[4]){const els=await p.$$('.pg');let i=1;for(const e of els){await e.screenshot({path:`pp-${i++}.png`});}}
console.log(await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(pg=>{const ft=pg.querySelector('.ft');const lim=ft?ft.getBoundingClientRect().top-pg.getBoundingClientRect().top-8:712;let mx=0;pg.querySelectorAll('.in *,.cv *').forEach(x=>{const r=x.getBoundingClientRect();mx=Math.max(mx,r.bottom-pg.getBoundingClientRect().top)});return pg.id+':'+Math.round(mx)+'/'+Math.round(lim)}).join(' ')));
await b.close();})();
