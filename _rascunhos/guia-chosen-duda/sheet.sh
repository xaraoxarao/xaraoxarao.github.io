cd /tmp/claude-0/s/932940097882/scratchpad/build && python3 -I gera_paginas.py ../site/chosen10anos/duda/paginas.html >/dev/null && node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:405,height:720},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/../site/chosen10anos/duda/paginas.html?pdf');await p.waitForTimeout(1200);
const ids=await p.evaluate(()=>[...document.querySelectorAll('section.pg')].map(s=>s.id));let out=[];
for(const id of ids){const r=await p.evaluate(id=>{const s=document.getElementById(id);const t=s.getBoundingClientRect().top;let m=0;s.querySelectorAll('.in *').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom-t)});return Math.round(m)},id);out.push(id+':'+r);
await (await p.\$('#'+id)).screenshot({path:'/tmp/claude-0/s/932940097882/scratchpad/all-'+id+'.png'});}console.log(out.join(' '));await b.close()})()" && python3 -c "
from PIL import Image
import glob
n=len(glob.glob('/tmp/claude-0/s/932940097882/scratchpad/all-p*.png'))
ims=[Image.open('/tmp/claude-0/s/932940097882/scratchpad/all-p%d.png'%i).convert('RGB') for i in range(1,12)]
w,h=ims[0].size;w2,h2=w//2,h//2;g=24
c=Image.new('RGB',(6*w2+7*g,2*h2+3*g),'#D8D5CF')
for k,im in enumerate(ims): c.paste(im.resize((w2,h2)),(g+(k%6)*(w2+g),g+(k//6)*(h2+g)))
c.save('/tmp/claude-0/s/932940097882/scratchpad/Guia Chosen - guia inteiro.jpg',quality=85)"
