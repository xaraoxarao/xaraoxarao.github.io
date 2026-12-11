"""Monta a versão de teste: corrige as páginas decifradas e cifra de novo.
Senhas vêm das variáveis PW_HILTON e PW_BENJAMIN. Nenhuma chave é impressa."""
import os, re, sys, shutil, subprocess, base64, json

SRC = '/home/claude/src'            # páginas decifradas (produção atual)
REPO = '/home/claude/xaraoxarao.github.io'
PLAIN = '/home/claude/plain'        # páginas corrigidas, em claro (não vai para o repositório)
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/teste'
B = '/home/claude/build'
REMEMBER_DEFAULT = os.environ.get('REMEMBER_DEFAULT', '0') == '1'
SALT = {'hilton': '599fbb295b934f4d13d0071d1a996561', 'benjamin': '8ee389e6bf58958638601cc8a7afab98'}
PWENV = {'hilton': 'PW_HILTON', 'benjamin': 'PW_BENJAMIN'}
KEYLINK = re.compile(r'#staticrypt_pwd=[0-9a-f]+')

def rep(s, a, b, count=1):
    n = s.count(a)
    assert n >= 1, 'não achei: ' + a[:120]
    if count == 1:
        assert n == 1, f'{n}x: ' + a[:120]
    return s.replace(a, b)

def sub(s, pat, repl, n_expected=None, flags=0):
    s2, n = re.subn(pat, repl, s, flags=flags)
    assert n >= 1 and (n_expected is None or n == n_expected), f'{n} ocorrências: {pat[:100]}'
    return s2

XSR_CSS = ('.xsr{position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;'
           'overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important}'
           '.xwait{opacity:.55;cursor:progress}[tabindex="-1"]:focus{outline:none}')
XRT = open(f'{B}/xrt.js').read()

def runtime(client):
    return f'<style>{XSR_CSS}</style><script>window.__XSALT="{SALT[client]}";</script><script>{XRT}</script>'

def inject_after_body(s, client):
    m = re.search(r'<body[^>]*>', s)
    return s[:m.end()] + runtime(client) + s[m.end():]

def no_keys(s, name):
    assert not KEYLINK.search(s), 'chave na URL em ' + name
    return s

# ---------- trechos comuns aos dois relatórios (índice e navegação) ----------
OPEN_IDX_OLD = ("function openIdx(e){if(e)e.preventDefault();ovl.hidden=false;document.body.classList.add('lock');const c=location.hash.slice(1);"
                "ovl.querySelectorAll('.oi').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+c||(c===''&&a.getAttribute('href')==='#')));"
                "setTimeout(()=>document.getElementById('ovx').focus(),30);}")
OPEN_IDX_NEW = ("function openIdx(e,trig){if(e&&e.preventDefault)e.preventDefault();const c=location.hash.slice(1);"
                "ovl.querySelectorAll('.oi').forEach(a=>{const on=a.getAttribute('href')==='#'+c||(c===''&&a.getAttribute('href')==='#');"
                "a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});"
                "XD.open(ovl,trig||(e&&e.currentTarget)||document.activeElement,document.getElementById('ovx'));}")
CLOSE_IDX_OLD = "function closeIdx(){ovl.hidden=true;document.body.classList.remove('lock');}"
CLOSE_IDX_NEW = "function closeIdx(r){XD.close(ovl,r)}ovl.__xclose=()=>closeIdx();"
OI_OLD = "ovl.querySelectorAll('.oi').forEach(a=>a.addEventListener('click',()=>closeIdx()));"
OI_NEW = ("ovl.querySelectorAll('.oi').forEach(a=>a.addEventListener('click',()=>{const same=a.getAttribute('href')===(location.hash||'#');"
          "closeIdx(same);if(!same)window.__xfp=1;}));"
          # depois de escolher no índice, o foco vai para o título do capítulo aberto
          "addEventListener('hashchange',()=>{if(!window.__xfp)return;window.__xfp=0;requestAnimationFrame(()=>{const h=location.hash.slice(1);"
          "let t=(h&&!ids.includes(h)&&document.getElementById(h))||document.querySelector('.pg:not([hidden]) h1,#cover:not([hidden]) h1,#home:not([hidden]) h1');"
          "if(t){if(!t.hasAttribute('tabindex'))t.setAttribute('tabindex','-1');t.focus({preventScroll:true})}})});")
HNAV_OLD = "document.querySelectorAll('.hnav a').forEach(a=>a.classList.toggle('on',a.dataset.t===cur));"
HNAV_NEW = ("document.querySelectorAll('.hnav a').forEach(a=>{const on=a.dataset.t===cur;a.classList.toggle('on',on);"
            "if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});")
TIX_OLD = '<a class="tix" href="#indice">'
TIX_NEW = '<a class="tix" href="#indice" role="button" aria-haspopup="dialog" aria-controls="ovl" aria-expanded="false">'

def common_report(s):
    s = rep(s, OPEN_IDX_OLD, OPEN_IDX_NEW)
    s = rep(s, CLOSE_IDX_OLD, CLOSE_IDX_NEW)
    s = rep(s, OI_OLD, OI_NEW)
    s = rep(s, HNAV_OLD, HNAV_NEW)
    s = rep(s, TIX_OLD, TIX_NEW)
    return s

# ---------- Hilton ----------
H_PDF = 'relatorio-novembro-2026.xenc'
H_PDF_NAME = 'Hilton Porto Alegre - Relatório de Comunicação - Novembro 2026.pdf'

def hilton_report(s):
    s = common_report(s)
    s = sub(s, r'href="/hilton/#staticrypt_pwd=[0-9a-f]+"', 'href="/hilton/"', 1)
    s = sub(s, r'(<a class="(?:cvd|cta)") href="pdf/#staticrypt_pwd=[0-9a-f]+" target="_blank" rel="noopener"',
            rf'\1 href="pdf/" data-xpdf="{H_PDF}" data-name="{H_PDF_NAME}"', 2)
    # visualizador: foco, nome, controles que só aparecem quando há o que navegar
    s = rep(s, "function open(list,start,isStory,label){", "function open(list,start,isStory,label,trig){")
    s = rep(s, "lab.textContent=label||'';",
            "lab.textContent=label||'';V.setAttribute('aria-label',(label||'').trim()||((trig&&trig.getAttribute('aria-label'))||'').replace(/^Ampliar: /,'')||'Imagem ampliada');const many=list.length>1;"
            "V.querySelector('.vwp').hidden=!many;V.querySelector('.vwn').hidden=!many;")
    s = rep(s, " V.hidden=false;document.body.classList.add('lock');show(start||0);V.querySelector('.vwx').focus();}",
            " show(start||0);XD.open(V,trig,V.querySelector('.vwx'));}")
    s = rep(s, "function close(){clearTimeout(t);V.hidden=true;document.body.classList.remove('lock');}",
            "function close(){clearTimeout(t);XD.close(V);}V.__xclose=close;")
    s = rep(s, "img.src=IM[it.k];cap.textContent=it.c||'';", "img.src=IM[it.k];img.alt=(it.c||'').trim()||V.getAttribute('aria-label')||'';cap.textContent=it.c||'';")
    s = rep(s, "if(e.key==='Escape')close();if(e.key==='ArrowRight')V.querySelector('.vwn').click();if(e.key==='ArrowLeft')show(i-1);e.stopPropagation()",
            "if(e.key==='Escape')close();if(L.length>1){if(e.key==='ArrowRight')V.querySelector('.vwn').click();if(e.key==='ArrowLeft')show(i-1);}e.stopPropagation()")
    s = rep(s, "if(Math.abs(dx)>60){dx<0?V.querySelector('.vwn').click():show(i-1)}", "if(L.length>1&&Math.abs(dx)>60){dx<0?V.querySelector('.vwn').click():show(i-1)}")
    s = rep(s, "g.querySelectorAll('[data-i]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();open(set.items,+a.dataset.i,set.story,set.label)}));",
            "g.querySelectorAll('[data-i]').forEach(a=>{a.setAttribute('role','button');a.setAttribute('aria-haspopup','dialog');"
            "const it=set.items[+a.dataset.i]||{};const fb=g.querySelector('figcaption b');const fs=g.querySelector('figcaption span');const lb=(set.label||'').trim()||(fb?fb.textContent.trim():'')||(fs?fs.textContent.trim():'')||(it.c||'').replace(/^[\\s\u00a0·]+/,'').trim()||'imagem';set.lb=lb;"
            "a.setAttribute('aria-label','Ampliar: '+lb);"
            "a.addEventListener('click',e=>{e.preventDefault();open(set.items,+a.dataset.i,set.story,set.label,a)})});")
    # setas de capítulo: nada de link vazio; nomes que dizem para onde vão
    s = rep(s, "pvs.forEach(a=>{a.setAttribute('href',pv);a.classList.toggle('off',false)});",
            "pvs.forEach(a=>{a.setAttribute('href',pv);a.classList.toggle('off',false);if(a.closest('.pgm'))a.setAttribute('aria-label',i>0?'Capítulo anterior':'Voltar à capa');"
            "else if(i===0)a.setAttribute('aria-label','Anterior: capa');else a.removeAttribute('aria-label')});")
    s = rep(s, "nxs.forEach(a=>{a.setAttribute('href',nx);if(a.closest('.pgm')===null){a.textContent=(i<SEQ.length-1)?'Próximo: '+((document.querySelector('#p-'+SEQ[i+1]+' h1')||{}).textContent||NM[SEQ[i+1]])+' →':'';}a.classList.toggle('off',i===SEQ.length-1&&h==='contato')});",
            "nxs.forEach(a=>{const last=i===SEQ.length-1;if(a.closest('.pgm')===null){if(last){a.textContent='';a.removeAttribute('href');a.setAttribute('aria-hidden','true');a.tabIndex=-1;}"
            "else{a.setAttribute('href',nx);a.removeAttribute('aria-hidden');a.removeAttribute('tabindex');a.textContent='Próximo: '+((document.querySelector('#p-'+SEQ[i+1]+' h1')||{}).textContent||NM[SEQ[i+1]])+' →';}}"
            "else{a.setAttribute('href',nx);a.setAttribute('aria-label',last?'Voltar à capa':'Próximo capítulo');}a.classList.toggle('off',last&&h==='contato')});")
    s = rep(s, "if(pgi)pgi.addEventListener('click',()=>document.querySelector('.tix').click());",
            "if(pgi){pgi.setAttribute('aria-haspopup','dialog');pgi.setAttribute('aria-label','Índice: '+pgi.textContent);"
            "addEventListener('hashchange',()=>pgi.setAttribute('aria-label','Índice: '+pgi.textContent));pgi.addEventListener('click',e=>openIdx(e,pgi));}")
    s = rep(s, '<a class="pv" href="#">← Anterior</a><a class="nxx" href="#">Próximo →</a>',
            '<a class="pv" href="#">← Anterior</a><a class="nxx" href="#">Próximo →</a>')
    # WCAG 1.4.10: a grade de três vídeos não estoura a tela de 320 px (abaixo de 360 px; acima disso nada muda)
    s = rep(s, '</head>', '<style>@media(max-width:359px){.g3>*{min-width:0}}</style></head>')
    return inject_after_body(s, 'hilton')

def hilton_client(s):
    s = sub(s, r'href="novembro-2026/#staticrypt_pwd=[0-9a-f]+"', 'href="novembro-2026/"', 2)
    s = sub(s, r'<a class="d" href="novembro-2026/pdf/#staticrypt_pwd=[0-9a-f]+" target="_blank" rel="noopener">',
            f'<a class="d" href="novembro-2026/pdf/" data-xpdf="novembro-2026/{H_PDF}" data-name="{H_PDF_NAME}">', 1)
    return inject_after_body(s, 'hilton')

def hilton_pdfpage(s):
    m = re.search(r'<script>const B="([A-Za-z0-9+/=]+)";.*?</script>', s, re.S)
    pdf = base64.b64decode(m.group(1))
    assert pdf[:5] == b'%PDF-'
    s = s[:m.start()] + (
        '<script>(function(){const a=document.getElementById("dl");'
        f'a.setAttribute("data-xpdf","../{H_PDF}");a.setAttribute("data-name","{H_PDF_NAME}");'
        'setTimeout(()=>XPDF.download(a),400);})();</script>') + s[m.end():]
    s = sub(s, r'<a class="v" href="\.\./#staticrypt_pwd=[0-9a-f]+">', '<a class="v" href="../">', 1)
    s = rep(s, '<a class="b" id="dl" href="#">', '<a class="b" id="dl" href="#">')
    return inject_after_body(s, 'hilton'), pdf

# ---------- Benjamin ----------
BJ_FILES = {
    'Benjamin-Osteria-Clipagem-Dezembro-2026.pdf': ('arquivos/clipagem-dezembro-2026.xenc', 'Benjamin Osteria - Clipagem - Dezembro 2026.pdf'),
    'Benjamin-Osteria-Planejamento-Novembro-Dezembro-2026.pdf': ('arquivos/planejamento-novembro-dezembro-2026.xenc', 'Benjamin Osteria - Planejamento - Novembro e Dezembro 2026.pdf'),
}

def bj_pdf_links(s, prefix):
    for f, (enc, name) in BJ_FILES.items():
        s = sub(s, rf'href="{re.escape(prefix + f)}" target="_blank" rel="noopener"',
                f'href="#" data-xpdf="{prefix}{enc}" data-name="{name}"')
    return s

def benjamin_report(s):
    s = common_report(s)
    s = bj_pdf_links(s, '../')
    s = rep(s, "document.querySelectorAll('[data-rel]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const o=document.getElementById('rel-'+a.dataset.rel);if(o){o.hidden=false;o.scrollTop=0;document.body.classList.add('lock')}}));",
            "document.querySelectorAll('[data-rel]').forEach(a=>{a.setAttribute('role','button');a.setAttribute('aria-haspopup','dialog');"
            "a.addEventListener('click',e=>{e.preventDefault();const o=document.getElementById('rel-'+a.dataset.rel);if(o){o.scrollTop=0;XD.open(o,a,o.querySelector('.relx'))}})});")
    s = rep(s, "function closeRel(){document.querySelectorAll('.relo').forEach(o=>o.hidden=true);document.body.classList.remove('lock')}",
            "function closeRel(){document.querySelectorAll('.relo').forEach(o=>{if(XD.isOpen(o))XD.close(o)})}"
            "document.querySelectorAll('.relo').forEach(o=>o.__xclose=()=>XD.close(o));")
    # cada release é um diálogo com nome (o título do release)
    def relo(m):
        rid = m.group(1)
        return f'<div class="ovl relo" id="rel-{rid}" role="dialog" aria-modal="true" aria-labelledby="rel-{rid}-t" hidden>'
    s = sub(s, r'<div class="ovl relo" id="rel-([a-z0-9-]+)" role="dialog" aria-modal="true" hidden>', relo)
    for rid in re.findall(r'id="rel-([a-z0-9-]+)" role="dialog"', s):
        i = s.find(f'id="rel-{rid}"'); j = s.find('<h2>', i)
        s = s[:j] + f'<h2 id="rel-{rid}-t">' + s[j + 4:]
    s = sub(s, r'<button type="button" class="relx">', '<button type="button" class="relx" aria-label="Fechar o release">')
    return inject_after_body(s, 'benjamin')

def benjamin_client(s):
    s = bj_pdf_links(s, '')
    return inject_after_body(s, 'benjamin')

# ---------- porta de senha ----------
GATE = open(f'{B}/gate.js').read()
GATE_CSS = (XSR_CSS +
    'button.staticrypt-toggle-password-visibility{-webkit-appearance:none;appearance:none;border:0;background:transparent;box-sizing:content-box;margin:0;'
    'display:block;line-height:0;color:inherit;opacity:1!important}'
    'button.staticrypt-toggle-password-visibility img{display:block;width:100%;height:100%;opacity:.25}'
    'button.staticrypt-toggle-password-visibility:focus-visible{outline:2px solid #111;outline-offset:-6px}'
    '.staticrypt-password-container:focus-within{box-shadow:0 1px 0 #111}'
    '.staticrypt-form .staticrypt-decrypt-button:focus-visible{outline:2px solid #111!important;outline-offset:3px}'
    '.staticrypt-remember input[type=checkbox]:focus-visible{outline:2px solid #111;outline-offset:3px}')

def template(enc_html):
    t = enc_html
    opened = re.search(r'const imgSrcEyeOpened =\s*"([^"]+)"', t).group(1)
    t = sub(t, r'<script>.*</script>', lambda m: '<!--XGATE--><script>' + GATE + '</script>', 1, re.S)
    t = rep(t, '<html class="staticrypt-html">', '<html lang="pt-BR" class="staticrypt-html">')
    t = rep(t, '<div id="staticrypt_loading" class="staticrypt-spinner-container">',
            '<div id="staticrypt_loading" class="staticrypt-spinner-container" role="status"><span class="xsr">Abrindo a página…</span>')
    t = sub(t, r'<input\s+id="staticrypt-password"\s+type="password"\s+name="password"\s+placeholder="Senha"\s+autofocus\s*/>',
            '<label for="staticrypt-password" class="xsr">Senha</label><input id="staticrypt-password" type="password" name="password" '
            'placeholder="Senha" autocomplete="current-password" autocapitalize="off" spellcheck="false" autofocus />', 1)
    t = sub(t, r'<img\s+class="staticrypt-toggle-password-visibility"\s+alt="Mostrar senha"\s+title="Mostrar senha"\s+src="([^"]+)"\s*/>',
            lambda m: ('<button type="button" id="staticrypt-toggle" class="staticrypt-toggle-password-visibility" aria-label="Mostrar senha" '
                       f'title="Mostrar senha" aria-controls="staticrypt-password" data-open="{opened}"><img src="{m.group(1)}" alt=""></button>'), 1)
    if not REMEMBER_DEFAULT:
        t = rep(t, '<input id="staticrypt-remember" type="checkbox" name="remember" checked />',
                '<input id="staticrypt-remember" type="checkbox" name="remember" />')
    t = rep(t, '</form>', '</form><p id="xstatus" class="xsr" role="status" aria-live="polite"></p>')
    i = t.rfind('</style>')
    t = t[:i] + GATE_CSS + t[i:]
    assert 'staticryptConfig' not in t and 'staticrypt_pwd=' not in t.replace('"staticrypt_pwd"', '')
    return t

PREVIEW = os.environ.get('PREVIEW') == '1'
def preview_links(html):
    for a, z in [('href="novembro-2026/"', 'href="novembro-2026/index.html"'), ('href="pdf/"', 'href="pdf/index.html"'),
                 ('href="../"', 'href="../index.html"'), ('href="/hilton/"', 'href="../index.html"'),
                 ('href="acompanhamento/"', 'href="acompanhamento/index.html"'), ('href="acompanhamento/#', 'href="acompanhamento/index.html#'),
                 ('href="novembro-2026/pdf/"', 'href="novembro-2026/pdf/index.html"')]:
        html = html.replace(a, z)
    return html

def encrypt_page(client, rel, html):
    if PREVIEW: html = preview_links(html)
    os.makedirs(os.path.dirname(f'{PLAIN}/{rel}'), exist_ok=True)
    open(f'{PLAIN}/{rel}', 'w', encoding='utf-8').write(no_keys(html, rel))
    tpl = template(open(f'{REPO}/{rel}', encoding='utf-8').read())
    tp = f'/tmp/tpl_{client}.html'; open(tp, 'w', encoding='utf-8').write(tpl)
    subprocess.run(['node', f'{B}/encrypt.mjs', 'page', PWENV[client], SALT[client], f'{PLAIN}/{rel}', tp, f'{OUT}/{rel}'], check=True,
                   stdout=subprocess.DEVNULL)

def encrypt_file(client, data_or_path, rel):
    os.makedirs(os.path.dirname(f'{OUT}/{rel}'), exist_ok=True)
    p = data_or_path
    if isinstance(data_or_path, bytes):
        p = f'/tmp/pdf_{client}.pdf'; open(p, 'wb').write(data_or_path)
    subprocess.run(['node', f'{B}/encrypt.mjs', 'file', PWENV[client], SALT[client], p, f'{OUT}/{rel}'], check=True, stdout=subprocess.DEVNULL)

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(REPO, OUT, ignore=shutil.ignore_patterns('.git'))
    rd = lambda r: open(f'{SRC}/{r}', encoding='utf-8').read()
    jobs = []
    jobs.append(('hilton', 'hilton/index.html', hilton_client(rd('hilton/index.html'))))
    jobs.append(('hilton', 'hilton/novembro-2026/index.html', hilton_report(rd('hilton/novembro-2026/index.html'))))
    pdfpage, hpdf = hilton_pdfpage(rd('hilton/novembro-2026/pdf/index.html'))
    jobs.append(('hilton', 'hilton/novembro-2026/pdf/index.html', pdfpage))
    jobs.append(('benjamin', 'benjamin/index.html', benjamin_client(rd('benjamin/index.html'))))
    jobs.append(('benjamin', 'benjamin/acompanhamento/index.html', benjamin_report(rd('benjamin/acompanhamento/index.html'))))
    for c, r, h in jobs:
        encrypt_page(c, r, h); print('página', r, flush=True)
    encrypt_file('hilton', hpdf, f'hilton/novembro-2026/{H_PDF}')
    open('/tmp/hilton_original.pdf', 'wb').write(hpdf)
    for f, (enc, _) in BJ_FILES.items():
        encrypt_file('benjamin', f'{REPO}/benjamin/{f}', f'benjamin/{enc}')
        os.remove(f'{OUT}/benjamin/{f}')          # o PDF aberto sai do site
    print('arquivos cifrados ok')

if __name__ == '__main__':
    main()
