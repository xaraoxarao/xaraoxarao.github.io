import re
# Guia da festa · Dez anos de Chosen · modelo LÁ (páginas em pé, 405 x 720)
import sys, os, html
from urllib.parse import quote
e = html.escape

UBER = "https://m.uber.com/ul/?action=setPickup&pickup=my_location&dropoff%5Blatitude%5D=-30.0012091&dropoff%5Blongitude%5D=-51.2047701&dropoff%5Bnickname%5D=Ferro%20Velho%20do%204%C2%BA%20Distrito&dropoff%5Bformatted_address%5D=Rua%20Doutor%20Jo%C3%A3o%20In%C3%A1cio%2C%20145%2C%20Navegantes%2C%20Porto%20Alegre"
MAPA = "https://www.google.com/maps/search/?api=1&query=Rua%20Doutor%20Jo%C3%A3o%20In%C3%A1cio%2C%20145%2C%20Navegantes%2C%20Porto%20Alegre&query_place_id=ChIJgfajkEx5GZURRbIge6eDmfc"
SYMPLA = "https://www.sympla.com.br/auth/v2?returnUrl=https%3A%2F%2Fwww.sympla.com.br%2Fmeus-ingressos"
RELEASE = "https://docs.google.com/document/d/1N7zCxXmxeHTzuttr0uxHkDdSJr3KG9tp9QDFzV5vtVE/preview"
FOTOS = "https://drive.google.com/drive/folders/1WXP6sgJRAuJbeDXzhmu59LsnMXbqSyvt"
WA_P = "https://wa.me/5551994384419"
WA_X = "https://wa.me/5521975211952"
SP = lambda q: "https://open.spotify.com/search/" + quote(q)
ARROBAS = "@chosenbeer @sandradesa_oficial @dimelo_imorrivel"
LEG = "Dez anos da Chosen, com Sandra Sá e Di Melo, no Ferro Velho do 4º Distrito."
N = 11

SEC = {2:"Boas-vindas",3:"Como chegar",4:"A Chosen",5:"Palco",6:"Pistinha",7:"Antes do show",8:"Para postar",9:"Quem faz",10:"Imprensa"}
def head(i=0):
    return f'<div class="hd2"><span>Dez anos de Chosen · Guia do convidado</span><span>{SEC.get(i,"")}</span></div>'

def foot(i, foto):
    f = (i - 2) / (N - 2) * 0.94
    return f'<div class="ft2"><span><b>XARÃO</b> — Comunicação e Relações Públicas</span><span>{i:02d}</span></div>'

def page(nome, primeiro, handle, foto, fem=True):
    P = []
    # 1 capa
    P.append(f'''<section class="pg pgcx" id="p1">
 <div class="ph cxph"><img src="../img/rua.jpg" alt=""><div class="cxn"><span>Para</span><b class="sf">{e(nome)}</b></div></div>
 <div class="cx1"><span>Guia do convidado</span>
  <h1 class="sf">Dez anos<br>de Chosen</h1>
  <p class="cxt sf">Dez anos cabem em doze horas.</p>
  <p class="cxd">Sábado, 12 de dezembro, 17h</p></div>
</section>''')
    # 2 boas-vindas · um bilhete: quem recebe (foto) → saudação → a noite e o guia → quem assina
    P.append(f'''<section class="pg pgme" id="p2">{head(2)}
 <div class="in" style="padding-top:30px">
  <div class="me9">{(f'<img src="../convidados/{foto}" alt="{e(nome)}">' if foto else '')}<i>{"Convidada" if fem else "Convidado"} da noite</i>{(f'<em>@{e(handle)}</em>' if handle else '')}</div>
  <h2 class="sf h2b">{e(primeiro)}, seja<br>{"bem-vinda" if fem else "bem-vindo"}!</h2>
  <p class="ld">Hoje a Chosen faz dez anos, e a festa é na rua: Sandra Sá, Di Melo e pistinha até as&nbsp;5h.</p>
  <p class="bd">Obrigado por aceitar o nosso convite. Este guia foi feito para a sua noite começar sem nenhuma preocupação: o caminho até o Ferro Velho, quem sobe ao palco e a que horas, as histórias por trás das músicas e quem procurar se precisar de algo. Boa festa.</p>
  <p class="sf sg22">Beijo,<br>Xarão e Potter</p>
 </div>
 {foot(2, foto)}</section>''')
    # 3 chegada · linhas de app (Blacklane): passo, informação e ação pequena à direita
    P.append(f'''<section class="pg pg3" id="p3">{head(3)}
 <div class="in" style="padding-top:40px">
  <h2 class="sf h2c">Como chegar.</h2>
  <div class="rows">
   <div class="rw"><i>01</i><div><span>Ingresso</span><p>O seu ingresso e o do acompanhante já estão no seu perfil da Sympla.</p></div><nav><a href="{SYMPLA}" target="_blank" rel="noopener">Entrar na Sympla</a></nav></div>
   <div class="rw"><i>02</i><div><span>Endereço</span><p><b>Ferro Velho do 4º Distrito</b><br>Rua Doutor João Inácio, 145<br>Navegantes · 4º Distrito</p></div><nav><a href="{UBER}" target="_blank" rel="noopener">Uber</a><a href="{MAPA}" target="_blank" rel="noopener">Mapa</a></nav></div>
   <div class="rw"><i>03</i><div><span>Horário</span><p>Os portões abrem às 17h. Chegue cedo, curta o rolê e evite filas.</p></div><nav></nav></div>
   <div class="rw"><i>04</i><div><span>Na festa</span><p>Rogério Potter recebe os convidados. Qualquer coisa, é só chamar.</p></div><nav><a href="{WA_P}" target="_blank" rel="noopener">WhatsApp</a></nav></div>
  </div>
 </div>
 {foot(3, foto)}</section>''')
    # 4 o fantástico mundo da Chosen (poema)
    P.append(f'''<section class="pg pgpo" id="p4">{head(4)}
 <div class="in" style="padding-top:36px">
  <h2 class="pot3">O fantástico mundo<br>da Chosen</h2>
  <p class="po3 sf">Era uma vez uma cerveja que virou <i>Estreito</i>, um Estreito que ficou <i>Largo</i> e um Largo que, aos dez anos, ganhou <i>uma cidade inteira.</i></p>
  <div class="qt7"><p>“Chegar aos dez anos é o reconhecimento do público que constrói essa história com a gente.”</p><span>Marcelo Caselli, sócio-fundador da Chosen</span></div>
 </div>
 {foot(4, foto)}</section>''')
    def at(h, nome_, d, q, hi=False):
        bt = f'<a href="{q}" target="_blank" rel="noopener">Spotify</a>' if q else '<span></span>'
        return f'<div class="lu{" hi" if hi else ""}"><i>{h}</i><b class="sf">{nome_}</b>{bt}<em>{d}</em></div>'
    # 5 palco
    P.append(f'''<section class="pg pgpalco" id="p5">{head(5)}
 <div class="ph" style="height:118px"><img src="../img/palco-sandra.jpg" alt="Sandra Sá" style="object-position:50% 50%"></div>
 <div class="in" style="padding-top:22px">
  <h2 class="sf h2c">No palco.</h2>
  <p class="ld5">Ao ar livre, das 17h à meia&#8209;noite.</p>
  <div class="lul">
  {at("17h","DJ Daniel Tamenpi","Abre a festa e toca nos intervalos.","")}
  {at("18h","Voluminho","Estreia em quinteto, com Javi Contrera no sax.","")}
  {at("19h30","Di Melo e Volumão","Com a Voluminho, sopros e percussão.","https://open.spotify.com/track/0yLJ1vY5e3IhFs2E67CaKg", True)}
  {at("21h","Sandra Sá","No repertório, “Olhos Coloridos” e “Vale Tudo”.","https://open.spotify.com/track/1SySq5a0zcPzgDWaRdcYwZ", True)}
  {at("22h30","Novo Extima","O pagode da Restinga fecha os shows.","https://open.spotify.com/track/4ScnvF05FN3UfCZKly65i7")}
  </div>
 </div>
 {foot(5, foto)}</section>''')
    # 6 pista
    P.append(f'''<section class="pg pgpista" id="p6">{head(6)}
 <div class="ph tri" style="height:262px"><img src="../img/a-vinezito.jpg" alt="Vinezito" style="object-position:50% 30%"><img src="../img/a-conci.jpg" alt="Conci" style="object-position:55% 30%"><img src="../img/a-viti.jpg" alt="Viti" style="object-position:35% 30%"></div>
 <div class="in" style="padding-top:22px">
  <h2 class="sf h2c">Na pistinha.</h2>
  <p class="ld5" style="margin-top:8px">Quando o palco apaga, à meia&#8209;noite, a pistinha acende e vai até as 5h.</p>
  <div class="lul" style="margin-top:24px">
  {at("0h","Transpira","O duo carioca abre a pistinha.","")}
  {at("2h","Vinezito, Conci e Viti","Os residentes do Largo, até as 5h.","")}
  </div>
  <div class="cm4"><span>Para comer</span><p class="sf">Panza Pizzeta e Zambrano Gastronomia</p></div>
 </div>
 {foot(6, foto)}</section>''')
    # 7 antes do show
    P.append(f'''<section class="pg pgantes" id="p7">{head(7)}
 <div class="ph" style="height:96px"><img src="../img/dimelo.jpg" alt="Di Melo" style="object-position:40% 35%"></div>
 <div class="in" style="padding-top:22px">
  <h2 class="sf h2c">Antes do show.</h2>
  <p class="ld6">A história por trás de três músicas de Sandra Sá e Di Melo.</p>
  <div class="ms">
   <div class="mu"><div class="mh"><b class="sf">Olhos Coloridos</b><span>Sandra Sá · 1982</span></div><a class="pl" href="https://open.spotify.com/track/3BKQEk4lDHC1gmRSxZVPN2" target="_blank" rel="noopener">Ouvir</a><p>Macau escreveu a letra depois de uma abordagem policial truculenta e a gravou numa fita em 1974. Oito anos depois, a música chegou à Sandra.</p></div>
   <div class="mu"><div class="mh"><b class="sf">Demônio Colorido</b><span>Sandra Sá · 1980</span></div><a class="pl" href="https://open.spotify.com/track/0Q3yIDotxOlTnCruYfz2Tq" target="_blank" rel="noopener">Ouvir</a><p>Os pais de Cazuza, João e Lucinha Araújo, amigos da Sandra, inscreveram a cantora no festival MPB 80, da Globo. A música ficou entre as dez finalistas e abriu a carreira dela.</p></div>
   <div class="mu"><div class="mh"><b class="sf">Kilariô</b><span>Di Melo · 1975</span></div><a class="pl" href="https://open.spotify.com/track/3LKYxRZ16ZZ1daIkThMIME" target="_blank" rel="noopener">Ouvir</a><p>Está no disco de estreia de Di Melo, com Hermeto Pascoal entre os músicos. O álbum foi redescoberto por DJs e colecionadores décadas depois.</p></div>
  </div>
 </div>
 {foot(7, foto)}</section>''')
    # 7 postar
    tags = '<br>'.join(f'<a href="https://instagram.com/{t[1:]}" target="_blank" rel="noopener">{t}</a>' for t in ARROBAS.split())
    P.append(f'''<section class="pg" id="p8">{head(8)}
 <div class="in" style="padding-top:20px">
  <h2 class="sf h2c">Para postar.</h2>
  <p class="ld5" style="margin-top:8px">Legendas prontas e os perfis certos para marcar.</p>
  <div class="cx" style="margin-top:20px"><span>Legendas · escolha uma e toque em Copiar</span><div class="lgb lg9"><div class="lgr"><p>Dez anos de @chosenbeer no Ferro Velho do 4º Distrito.</p><button type="button" data-t="Dez anos de @chosenbeer no Ferro Velho do 4º Distrito.">Copiar</button></div><div class="lgr"><p>Sandra Sá, Di Melo e pistinha até as&nbsp;5h nos dez anos da @chosenbeer.</p><button type="button" data-t="Sandra Sá, Di Melo e pistinha até as 5h nos dez anos da @chosenbeer.">Copiar</button></div><div class="lgr"><p>É festa pra quem gosta de festa: dez anos de @chosenbeer.</p><button type="button" data-t="É festa pra quem gosta de festa: dez anos de @chosenbeer.">Copiar</button></div></div></div>
  <div class="cx"><span>Perfis · toque no @ para copiar</span><div class="tbx tb9"><span class="tgl">No palco</span><div class="tc"><button type="button" class="tp" data-t="@sandradesa_oficial">@sandradesa_oficial</button><button type="button" class="tp" data-t="@dimelo_imorrivel">@dimelo_imorrivel</button><button type="button" class="tp" data-t="@voluminho_">@voluminho_</button><button type="button" class="tp" data-t="@novoextima_oficial">@novoextima_oficial</button><button type="button" class="tp" data-t="@sopedradamusical">@sopedradamusical</button></div><span class="tgl">Na pistinha</span><div class="tc"><button type="button" class="tp" data-t="@transpiratranspira">@transpiratranspira</button><button type="button" class="tp" data-t="@vinezito">@vinezito</button><button type="button" class="tp" data-t="@matheusconci">@matheusconci</button><button type="button" class="tp" data-t="@vitinobeat">@vitinobeat</button></div><span class="tgl">A casa</span><div class="tc"><button type="button" class="tp" data-t="@chosenbeer">@chosenbeer</button><button type="button" class="tp" data-t="@largo.chosen">@largo.chosen</button><button type="button" class="tp" data-t="@fv4distrito">@fv4distrito</button></div><span class="tgl">Se for postar, marque a gente também</span><div class="tc"><button type="button" class="tp" data-t="@xaraoxarao">@xaraoxarao</button><button type="button" class="tp" data-t="@rogeriopotter">@rogeriopotter</button></div></div></div>
 </div>
 {foot(8, foto)}</section>''')
    # 9 quem faz
    P.append(f'''<section class="pg" id="p9">{head(9)}
 <div class="in" style="padding-top:48px">
  <h2 class="sf h2c">Quem faz<br>a Chosen.</h2>
  <div class="so8">
   <p><b class="sf">Marcelo Caselli</b>Sócio-fundador</p>
   <p><b class="sf">Ricardo Cioba</b>Sócio-fundador</p>
   <p><b class="sf">Rudolf Langue</b>Mestre cervejeiro e sócio</p>
   <p><b class="sf">Rafael Alba</b>Sócio</p>
  </div>
  <p class="ld8">Conheça também os endereços da Chosen.</p>
  <div class="en8">
   <div><p><b class="sf">Estreito</b>Rua Vasco da Gama, 542 · Bom Fim</p><a href="https://www.google.com/maps/search/?api=1&query=Rua%20Vasco%20da%20Gama%2C%20542%2C%20Porto%20Alegre" target="_blank" rel="noopener">Mapa</a></div>
   <div><p><b class="sf">Largo</b>Avenida São Paulo, 901 · 4º Distrito</p><a href="https://www.google.com/maps/search/?api=1&query=Avenida%20S%C3%A3o%20Paulo%2C%20901%2C%20Porto%20Alegre" target="_blank" rel="noopener">Mapa</a></div>
  </div>
 </div>
 {foot(9, foto)}</section>''')
    # 9 final · modelo do fechamento do Natal que Conecta
    P.append(f'''<section class="pg" id="p10">{head(10)}
 <div class="in" style="padding-top:48px">
  <h2 class="sf h2c">Material<br>de imprensa.</h2>
  <p class="ld5" style="margin-top:10px">Release, fotos com créditos e, depois, acesso à cobertura completa.</p>
  <div class="ims">
   <div class="im"><div><b class="sf">Release</b><p>O texto oficial dos dez anos da Chosen.</p></div><a href="{RELEASE}" target="_blank" rel="noopener">Abrir</a></div>
   <div class="im"><div><b class="sf">Fotos de divulgação</b><p>Sandra Sá, Di Melo e o espaço da festa.</p></div><a href="{FOTOS}" target="_blank" rel="noopener">Abrir</a></div>
   <div class="im"><div><b class="sf">Fotos da festa</b><p>A cobertura de hoje, publicada depois da festa.</p></div><a href="https://drive.google.com/drive/folders/1gmf0WJdjNxzY4SwIqPGTPPkRFfzebhLQ" target="_blank" rel="noopener">Abrir</a></div>
   <div class="im impdf"><div><b class="sf">O seu guia em PDF</b><p>Para guardar e abrir mesmo sem internet.</p></div><a href="guia.pdf" target="_blank" rel="noopener">Baixar</a></div>
  </div>
 </div>
 {foot(10, foto)}</section>''')
    # 11 fechamento · como o relatório do Hilton
    P.append(f'''<section class="pg pgfim" id="p11">
 <div class="wm20"><img src="../img/xarao.png" alt="xarão"><p>Comunicação e Relações Públicas</p></div>
 <div class="fim2">
  <div class="fg"><div><b class="sf">Xarão</b><i>Direção</i><a href="mailto:xarao@xarao.com.br">xarao@xarao.com.br</a><a href="{WA_X}" target="_blank" rel="noopener">+55 21 97521-1952</a></div><div><b class="sf">Rogério Potter</b><i>Atendimento e RP</i><a href="mailto:rogeriopotter.rp@gmail.com">rogeriopotter.rp@gmail.com</a><a href="{WA_P}" target="_blank" rel="noopener">+55 51 99438-4419</a></div></div>
 </div>
</section>''')
    order=[0,1,2,4,5,6,3,8,7,9,10]  # capa, boas-vindas, chegar, palco, pistinha, antes, poema, quem faz, postar, imprensa, fechamento
    Q=[P[k] for k in order]
    out=[]
    for n,html in enumerate(Q,1):
        html=re.sub(r'id="p\d+"', f'id="p{n}"', html, count=1)
        html=re.sub(r'(<div class="ft2"><span>.*?</span><span>)\d+(</span>)', lambda m: f'{m.group(1)}{n:02d}{m.group(2)}', html)
        out.append(html)
    return out

CSS = '''
@font-face{font-family:News;src:url(../fonts/newsreader.ttf);font-display:swap}
@font-face{font-family:News;font-style:italic;src:url(../fonts/newsreader-italic.ttf);font-display:swap}
@font-face{font-family:Hk;src:url(../fonts/hanken.ttf);font-display:swap}
:root{--ink:#1E1D1B;--soft:#8A8780;--line:#E4E1DB;--acc:#1E1D1B;--s:.963}
*{margin:0;padding:0;box-sizing:border-box}
html{background:#ECEAE6;-webkit-text-size-adjust:100%}
body{font-family:Hk,Helvetica,Arial,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased;padding:calc(14px*var(--s)) 0 calc(40px*var(--s))}
a{color:inherit;text-decoration:none}img{display:block}
.pw{width:calc(405px*var(--s));height:calc(720px*var(--s));margin:0 auto calc(14px*var(--s));overflow:hidden;box-shadow:0 1px 10px rgba(0,0,0,.06)}
.pg{position:relative;width:405px;height:720px;background:#fff;overflow:hidden;transform:scale(var(--s));transform-origin:0 0;border-top:3px solid var(--acc)}
.sf{font-family:News,Georgia,serif;font-weight:300}
.a{color:var(--acc)}
.lb{display:block;font:500 10.5px/1.5 Hk;letter-spacing:.2em;text-transform:uppercase}
.lb.s{color:var(--soft)}
.hd{padding:24px 26px 0;font:500 9px/1.6 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--soft)}
.hd span{display:block}.hd .a{color:var(--acc)}
.in{padding:0 26px}
h2.sf{font-size:36px;line-height:1.02;letter-spacing:-.02em;margin-top:10px}
.tx{font:400 16px/1.5 Hk;color:#3F3E3B;margin-top:12px;max-width:353px}
.tx .a{font-weight:500}
.ph{width:100%;overflow:hidden;background:#222}
.ph img{width:100%;height:100%;object-fit:cover}
.ph.duo{display:grid;grid-template-columns:1fr 1fr;gap:3px;background:#fff}
/* capa */
.cv{text-align:center;padding-top:30px}
.cv h1{font-size:42px;line-height:1;letter-spacing:-.03em;margin-top:10px;white-space:nowrap}
.cvl{display:block;font:600 11.5px/1 Hk;letter-spacing:.24em;text-transform:uppercase;color:var(--acc)}
.dt{font:400 12px/1 Hk;color:#4A4843;margin-top:16px}
.cvf{position:absolute;left:0;right:0;bottom:26px;text-align:center;font:500 9px/1 Hk;letter-spacing:.24em;text-transform:uppercase;color:var(--soft)}
.c2t{display:flex;justify-content:space-between;padding:16px 24px 0;font:600 10.5px/1.2 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--ink)}.c2t span:first-child{color:var(--acc)}
.c2h{font-size:76px;font-weight:400;line-height:.9;letter-spacing:-.045em;padding:22px 22px 0}
.c2b{position:absolute;left:24px;right:24px;bottom:22px;display:flex;justify-content:space-between;font:500 10.5px/1.3 Hk;color:var(--ink)}
/* boas-vindas */
.me7{display:flex;align-items:center;gap:20px}.me7 .pt{flex:none}.me7 i{display:block;font:500 9.5px/1 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--soft);font-style:normal;margin-bottom:9px}.me7 b{display:block;font-size:24px;line-height:1.1;font-weight:300}.me7 em{display:block;font:400 13px/1 Hk;color:var(--soft);font-style:normal;margin-top:8px}
.sg2{margin-top:30px}.sg2 img{display:block;width:74px}
.ld{font:400 19.5px/1.38 Hk;color:var(--ink);letter-spacing:-.01em;margin-top:22px;max-width:353px;text-wrap:balance}
.bd{font:400 14.5px/1.6 Hk;color:#6A6760;margin-top:14px;max-width:330px;text-wrap:pretty}
.pt{display:block;width:112px;height:112px;border-radius:50%;object-fit:cover;object-position:50% 40%;padding:5px;border:1px solid #D9D5CD;background:#fff}
.h2c{font-size:52px!important;line-height:1!important;letter-spacing:-.035em!important;margin-top:0!important}
.pg3 .kv{margin-top:20px}.pg3 .kv1{margin-top:34px}.pg3 .kv b{font-weight:500;color:var(--ink)}.pg3 .kv span{color:var(--soft)}.pg3 .sub{margin-top:8px;color:#55534E}
.ajd{position:absolute;left:26px;right:26px;bottom:60px;font:400 13.5px/1.5 Hk;color:var(--soft)}.ajd .acts2{margin-top:10px}
.stp{display:grid;grid-template-columns:34px 1fr;margin-top:24px}.stp i{font:italic 300 17px/1.2 News;color:var(--soft)}.stp span{display:block;font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin:4px 0 8px}.stp p{font:400 15px/1.48 Hk;color:#2B2A27;text-wrap:pretty}.stp b{font-weight:500}
.acts2.one{grid-template-columns:1fr}
.rows{margin-top:26px;border-top:1px solid #E6E3DD}.rw{display:grid;grid-template-columns:30px 1fr auto;gap:0 8px;padding:16px 0 15px;border-bottom:1px solid #E6E3DD;align-items:start}.rw i{font:italic 300 16px/1.2 News;color:var(--soft)}.rw span{display:block;font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin:3px 0 7px}.rw p{font:400 14px/1.45 Hk;color:#2B2A27;text-wrap:pretty}.rw b{font-weight:500}.rw nav{display:flex;flex-direction:column;align-items:flex-end;gap:8px;padding-top:20px}.rw nav a,.ajd2 a{display:block;width:104px;text-align:center;border:1px solid #CFCAC1;border-radius:30px;padding:9px 0 8px;font:500 11.5px/1 Hk;color:var(--ink);white-space:nowrap}
.ajd2{position:absolute;left:26px;right:26px;bottom:60px;display:flex;justify-content:space-between;align-items:flex-end;gap:16px;font:400 13px/1.45 Hk;color:var(--soft)}.ajd2 p{max-width:230px}.ajd2 a{flex:none}
.blk{margin-top:24px}
.lus{display:block;font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin:16px 0 6px}
.lul{border-top:1px solid #E6E3DD}.lu{display:grid;grid-template-columns:50px 1fr auto;gap:0 10px;align-items:center;padding:6px 0 5px;border-bottom:1px solid #E6E3DD}.lu i{font:500 14px/1 Hk;font-style:normal;letter-spacing:-.01em;color:var(--ink);font-variant-numeric:tabular-nums;align-self:start;padding-top:4px}.lu b{display:block;font-size:18px;line-height:1.2;font-weight:300}.lu em{display:block;font:400 12px/1.35 Hk;color:#6A6760;font-style:normal;margin-top:2px}.lu a{display:block;width:70px;text-align:center;border:1px solid #CFCAC1;border-radius:30px;padding:7px 0 6px;font:500 10.5px/1 Hk;color:var(--ink);text-decoration:none}
.ld5{font:400 13.5px/1.45 Hk;color:#6A6760;margin:8px 0 0;max-width:300px;text-wrap:balance}
.lus b{color:var(--ink);font-weight:600;margin-right:8px}
.lu.hi{padding:10px 0 9px}.lu.hi b{font-size:27px;line-height:1.05;letter-spacing:-.015em}.lu.hi em{margin-top:5px}.lu.hi i{padding-top:9px}.lu.hi a{margin-top:1px}
.lu{align-items:start!important}.lu a{margin-top:-2px}
.luh{display:grid;grid-template-columns:50px 1fr 70px;gap:0 10px;margin-top:20px;padding-bottom:7px;border-bottom:1px solid #E6E3DD;font:500 9px/1 Hk;letter-spacing:.18em;text-transform:uppercase;color:var(--soft)}.luh span:last-child{text-align:center;letter-spacing:.12em}
.luh+.lul{border-top:0}
.ph.tri{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2px;background:#fff}.ph.tri img{height:100%}
.pgpalco .luh,:is(.pgpalco,.pgpista) .lu{grid-template-columns:54px 1fr 68px;gap:0 8px}
:is(.pgpalco,.pgpista) .lu>span{display:none}:is(.pgpalco,.pgpista) .lu:not(:has(a))>div{grid-column:2/4}
:is(.pgpalco,.pgpista) .lu.hi b{font-size:25px}:is(.pgpalco,.pgpista) .lu em{font-size:12px}
:is(.pgpalco,.pgpista) .lu{padding:10px 0 9px}
:is(.pgpalco,.pgpista) .lu i{font:300 20px/1 News;letter-spacing:-.02em;color:var(--ink);padding-top:1px;font-variant-numeric:lining-nums tabular-nums}
:is(.pgpalco,.pgpista) .lu.hi i{padding-top:4px}
:is(.pgpalco,.pgpista) .lu em{color:#77736B}
:is(.pgpalco,.pgpista) .lu a{width:68px;background:var(--ink);border-color:var(--ink);color:#fff;padding:8px 0 7px;font:500 11px/1 Hk;margin-top:-1px}
:is(.pgpalco,.pgpista) .lu a:before{content:"";display:inline-block;width:0;height:0;border-left:6px solid #fff;border-top:4px solid transparent;border-bottom:4px solid transparent;margin-right:6px;vertical-align:0}
:is(.pgpalco,.pgpista) .lu.hi a{margin-top:2px}
:is(.pgpalco,.pgpista) .lu i{font:500 16px/1 Hk!important;letter-spacing:-.01em!important;padding-top:4px!important}
:is(.pgpalco,.pgpista) .lu.hi i{padding-top:9px!important}
:is(.pgpalco,.pgpista) .lu b{font-weight:430!important;letter-spacing:-.005em}
:is(.pgpalco,.pgpista) .lu.hi b{font-weight:400!important}
:is(.pgpalco,.pgpista) .lu em{color:#5F5B54!important;font-size:12.5px!important}
.pgpalco .luh{color:#6F6B64}
/* p5 · grade de 8px, linha de base comum */
.pgpalco .h2c{margin-bottom:0}
.pgpalco .ld5{margin-top:8px}
.pgpalco .luh{margin-top:16px;padding-bottom:8px}
.pgpalco .luh,:is(.pgpalco,.pgpista) .lu,:is(.pgpalco,.pgpista) .lu.hi{display:grid;grid-template-columns:56px 1fr 72px;column-gap:8px}
:is(.pgpalco,.pgpista) .lu,:is(.pgpalco,.pgpista) .lu.hi{align-items:baseline!important;padding:10px 0!important;row-gap:0}
:is(.pgpalco,.pgpista) .lu i,:is(.pgpalco,.pgpista) .lu.hi i{grid-column:1;grid-row:1;padding-top:0!important;align-self:baseline}
:is(.pgpalco,.pgpista) .lu b{grid-column:2;grid-row:1;align-self:baseline}
:is(.pgpalco,.pgpista) .lu b:only-of-type{grid-column:2/4}
:is(.pgpalco,.pgpista) .lu>a,:is(.pgpalco,.pgpista) .lu.hi>a{grid-column:3;grid-row:1;align-self:baseline;margin:0!important;width:72px}
:is(.pgpalco,.pgpista) .lu em{grid-column:2/4;grid-row:2;margin-top:4px!important}
:is(.pgpalco,.pgpista) .lu>span{display:none}
.pgpalco .luh span:last-child{text-align:center}
.pgantes .hs{border-top:1px solid #E6E3DD;padding-top:10px;margin-top:12px}
.pgantes .hs:first-of-type{margin-top:16px}
.pgantes .hs b{display:block;font-size:20px;line-height:1.2;font-weight:430}
.pgantes .hs p{font:400 13px/1.42 Hk;color:#5F5B54;margin-top:4px}
.pgantes .pl{display:inline-block;margin-top:8px;background:var(--ink);color:#fff;border-radius:30px;padding:9px 14px 8px 12px;font:500 11.5px/1 Hk;text-decoration:none}
.pgantes .pl:before{content:"";display:inline-block;border-left:6px solid #fff;border-top:4px solid transparent;border-bottom:4px solid transparent;margin-right:7px}
/* p8 p9 · linhas com ação */
.cpl{border-top:1px solid #E6E3DD}
.cpr{display:grid;grid-template-columns:1fr 104px;column-gap:12px;align-items:start;padding:12px 0;border-bottom:1px solid #E6E3DD}
.cpr>span{grid-column:1/3;font:500 9px/1 Hk;letter-spacing:.18em;text-transform:uppercase;color:#6F6B64;margin-bottom:8px}
.cpr p{font-size:18px;line-height:1.3;font-weight:430;color:var(--ink)}
.cpr p a{color:var(--ink);text-decoration:none}
.cpr p em{display:block;font:400 12.5px/1.4 Hk;color:#5F5B54;font-style:normal;margin-top:4px}
.cpr button,.cpr nav a{display:block;width:104px;text-align:center;border:1px solid #CFCAC1;border-radius:30px;padding:9px 0 8px;font:500 11.5px/1 Hk;color:var(--ink);background:none;text-decoration:none;cursor:pointer}
.cpr nav a+a{margin-top:8px}
.cpr button.ok{background:var(--ink);color:#fff;border-color:var(--ink)}
/* p9 · fechamento como no Natal que Conecta */
.lk9{margin-top:16px;display:flex;gap:20px}.lk9 a{font:500 13px/1.3 Hk;color:var(--ink);text-decoration:none;border-bottom:1px solid #CFCAC1;padding-bottom:2px}
.fio9{display:block;width:32px;height:1px;background:#CFCAC1;margin-top:40px}
.dv9{font-size:22px;line-height:1.2;font-weight:300;margin-top:16px;letter-spacing:-.01em}
.ct9{display:grid;grid-template-columns:1fr 1fr;column-gap:16px;margin-top:16px}
.ct9 b{display:block;font:500 14px/1.3 Hk;color:var(--ink)}
.ct9 span{display:block;font:400 11.5px/1.3 Hk;color:#77736B;margin-top:2px}
.ct9 a{display:block;font:400 13px/1.4 Hk;color:var(--ink);text-decoration:none;margin-top:8px}
.ct9 a+a{margin-top:2px;color:#5F5B54}
.wm9{position:absolute;left:25px;bottom:72px}.wm9 img{width:230px;display:block}
.nm9{display:grid;grid-template-columns:1fr auto;align-items:baseline;padding:12px 0;border-bottom:1px solid #E6E3DD}
.nm9 b{font-size:19px;line-height:1.2;font-weight:430;order:1}
.nm9 span{order:2;font:400 12px/1.3 Hk;color:#77736B;text-align:right}
.hd2{display:flex;justify-content:space-between;margin:0 26px;padding:22px 0 10px;border-bottom:1px solid #E6E3DD;font:500 8px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#77736B}
.hd2+.ph{margin-top:16px}
.ft2{position:absolute;left:26px;right:26px;bottom:18px;display:flex;justify-content:space-between;padding-top:10px;border-top:1px solid #E6E3DD;font:500 8px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#77736B}
.cpr nav .sb{display:block;width:104px;text-align:center;padding:9px 0 8px;font:500 11.5px/1 Hk;color:#77736B;border:1px dashed #CFCAC1;border-radius:30px}
.fx{position:absolute;left:0;right:0;top:270px;text-align:center}.fx img{width:150px;display:block;margin:0 auto}.fx p{font:400 9.5px/1 Hk;color:#77736B;margin-top:10px}
.fc{position:absolute;left:26px;right:26px;bottom:56px;text-align:center}
.fc>span{display:block;font:500 8px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#77736B}
.fcg{display:grid;grid-template-columns:1fr 1fr;margin-top:14px}
.fcg b{display:block;font:500 12px/1.3 Hk;color:var(--ink)}.fcg i{display:block;font:400 10.5px/1.3 Hk;color:#77736B;font-style:normal}.fcg a{display:block;font:400 11px/1.3 Hk;color:var(--ink);text-decoration:none;margin-top:6px}
.pot2{font:500 27px/.95 Hk;letter-spacing:-.03em;text-transform:uppercase;color:var(--ink);max-width:300px}
.po2{font-size:33px;line-height:1.08;letter-spacing:-.025em;color:var(--ink);margin-top:32px;font-weight:300;padding-top:24px;border-top:1px solid #E6E3DD}.po2 i{font-style:italic}
.pol2{margin-top:32px;padding-top:10px;border-top:1px solid #E6E3DD}.pol2 p{font:400 11.5px/1.7 Hk;color:#77736B}.pol2 a{color:var(--ink);font-weight:500;margin-left:4px;text-decoration:none}
.pgantes .hs{display:grid;grid-template-columns:1fr 72px;column-gap:12px;align-items:baseline}
.pgantes .hs b{grid-column:1;grid-row:1}.pgantes .hs p{grid-column:1/3;grid-row:2}
.pgantes .hs .pl{grid-column:2;grid-row:1;margin-top:0;width:72px;text-align:center;padding:8px 0 7px;font-size:11px}
.cps p{font:400 13.5px/1.4 Hk!important;color:var(--ink)}
.cps{padding:10px 0!important}.cps>span{margin-bottom:6px!important}
.cps button{width:84px!important;padding:8px 0 7px!important;font-size:11px!important}
.cpr.cps{grid-template-columns:1fr 84px}
.pgantes .ms{margin-top:16px;border-top:1px solid #E6E3DD}
.pgantes .mu{display:grid;grid-template-columns:1fr 72px;column-gap:12px;align-items:center;padding:10px 0;border-bottom:1px solid #E6E3DD}
.pgantes .mh b{display:block;font-size:21px;line-height:1.1;font-weight:430;font-style:italic}
.pgantes .mh span{display:block;font:500 9px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#77736B;margin-top:6px}
.pgantes .mu .pl{grid-column:2;grid-row:1;margin:0;width:72px;text-align:center;padding:8px 0 7px;font-size:11px}
.pgantes .mu p{grid-column:1/3;grid-row:2;font:400 13px/1.45 Hk;color:#5F5B54;margin-top:6px}
.cxs{margin-top:20px}
.cx{margin-top:14px}.cx>span{display:block;font:500 9px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#6F6B64;margin-bottom:6px}
.cxb{display:grid;grid-template-columns:1fr auto;align-items:center;column-gap:12px;border:1px solid #D9D5CD;border-radius:12px;padding:10px 10px 10px 14px}
.cxb p{font:400 13.5px/1.4 Hk;color:var(--ink)}
.cxb button{background:var(--ink);color:#fff;border:0;border-radius:30px;padding:8px 14px 7px;font:500 11px/1 Hk;cursor:pointer}
.cxb button.ok{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.cxn{font:400 12px/1.45 Hk;color:#77736B;margin-top:8px}
.qm{display:block;margin-top:18px;font:500 9px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#6F6B64}
.qmi{font:400 12.5px/1.45 Hk;color:#5F5B54;margin-top:6px}
.qg{display:block;margin-top:14px;font:400 12px/1 News;font-style:italic;color:var(--ink)}
.hl{margin-top:4px;border-top:1px solid #E6E3DD}
.hr2{display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-bottom:1px solid #E6E3DD}
.hr2 span{font:400 13.5px/1.3 Hk;color:var(--ink)}
.hb{width:172px;text-align:center;background:none;border:1px solid #CFCAC1;border-radius:30px;padding:8px 0 7px;font:500 11px/1 Hk;color:var(--ink);cursor:pointer}
.hb.ok{background:var(--ink);color:#fff;border-color:var(--ink)}
.fu{margin-top:14px}.fu>span{display:block;font:500 9px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#6F6B64}
.fu>div{display:grid;grid-template-columns:1fr auto;column-gap:12px;align-items:center;margin-top:6px}.fu p{font:400 12.5px/1.4 Hk;color:#5F5B54}
.fu a{display:block;border:1px solid #CFCAC1;border-radius:30px;padding:8px 12px 7px;font:500 11px/1 Hk;color:var(--ink);text-decoration:none;white-space:nowrap}
.mg{font:400 12.5px/1.4 Hk;color:#5F5B54;margin-top:16px}
.hg{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px}
.hg .hb{width:100%}
.mks{margin-top:24px;border-top:1px solid #E6E3DD}
.mk{display:grid;grid-template-columns:78px 1fr 72px;column-gap:10px;align-items:baseline;padding:10px 0;border-bottom:1px solid #E6E3DD}
.mk span{font:500 8.5px/1.3 Hk;letter-spacing:.16em;text-transform:uppercase;color:#6F6B64}
.mk p{font:400 13px/1.6 Hk;color:var(--ink)}
.mkb{width:72px;text-align:center;background:none;border:1px solid #CFCAC1;border-radius:30px;padding:7px 0 6px;font:500 10.5px/1 Hk;color:var(--ink);cursor:pointer;align-self:start}
.mkb.ok{background:var(--ink);color:#fff;border-color:var(--ink)}
.tbx{border:1px solid #D9D5CD;border-radius:12px;padding:6px 14px 12px}
.tbx .tgl{display:block;font:500 8.5px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#6F6B64;margin-top:9px;font-style:normal}
.tc{display:flex;flex-wrap:wrap;gap:4px;margin-top:5px}
.tp{background:#F1EFEA;border:0;border-radius:6px;padding:5px 8px 4px;font:400 12px/1 Hk;color:var(--ink);cursor:pointer}
.tp.ok{background:var(--ink);color:#fff}
.lgb{border:1px solid #D9D5CD;border-radius:12px;padding:0 10px 0 14px}
.lgr{display:grid;grid-template-columns:1fr auto;column-gap:12px;align-items:center;padding:8px 0}
.lgr+.lgr{border-top:1px solid #ECE9E3}
.lgr p{font:400 13px/1.4 Hk;color:var(--ink)}
.lgr button{background:var(--ink);color:#fff;border:0;border-radius:30px;padding:7px 12px 6px;font:500 10.5px/1 Hk;cursor:pointer}
.lgr button.ok{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.pot3{font:500 44px/.9 Hk;letter-spacing:-.04em;text-transform:uppercase;color:var(--ink);margin-left:-2px}
.po3{font-size:41px;line-height:1.04;letter-spacing:-.025em;color:var(--ink);margin-top:30px;font-weight:300}.po3 i{font-style:italic}
.pol3{position:absolute;left:26px;right:26px;bottom:60px}.pol3 p{font:400 11.5px/1.8 Hk;color:#77736B}.pol3 a{color:var(--ink);font-weight:500;margin-left:4px;text-decoration:none}
.qt3{position:absolute;left:26px;right:26px;bottom:58px;padding-top:12px;border-top:1px solid #E6E3DD}
.qt3 p{max-width:320px;font-size:17px;line-height:1.3;font-style:italic;font-weight:300;color:var(--ink);text-wrap:pretty}
.qt3 span{display:block;margin-top:8px;font:500 8.5px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:#6F6B64}
.cv h1.cvh{font:500 48px/.9 Hk;letter-spacing:-.045em;text-transform:uppercase;white-space:normal;margin-top:12px;color:var(--ink)}
.sg3{display:flex;align-items:center;gap:16px;margin-top:30px;padding-top:16px;border-top:1px solid #E6E3DD}
.sg3 img{width:104px;display:block}
.sg3 p{font:400 11.5px/1.4 Hk;color:#77736B}.sg3 b{display:block;font:500 12.5px/1.3 Hk;color:var(--ink)}
.pg3 .rw i{font:500 12px/1.4 Hk!important;font-style:normal!important;color:#8A8780!important;letter-spacing:.02em}
:root{--pet:#1E1D1B}
/* rodada 2 · palco */
.pgpalco .ld5{margin-top:10px!important}
.pgpalco .luh{margin-top:26px!important}
.pgpalco .lu b,.pgpalco .lu.hi b{font-size:21px!important;font-weight:430!important;line-height:1.15!important}
.pgpalco .lu i,.pgpista .lu i{color:var(--pet)!important}
.pgpalco .lu:last-child,.pgpista .lu:last-child,.pgantes .mu:last-child,.pg3 .rw:last-child{border-bottom:0!important}
/* rodada 3 · só o cabeçalho e o rodapé têm fio */
.rows,.rw,.lul,.lu,.luh,.ms,.mu,.mks,.mk,.cpl,.cpr,.qt3,.sg3,.hl,.hr2,.fu,.pol2,.pol3,.lgr+.lgr{border-top:0!important;border-bottom:0!important}
.rw{padding:14px 0!important}.lu,.pgpalco .lu,.pgpista .lu{padding:9px 0!important}.mu{padding:10px 0!important}
.pgpalco .luh{padding-bottom:2px!important}
.cm4{margin-top:30px}.cm4 span{display:block;font:500 9px/1 Hk;letter-spacing:.18em;text-transform:uppercase;color:var(--pet)}.cm4 p{font-size:20px;line-height:1.25;font-weight:400;margin-top:8px;color:var(--ink)}
.pgantes .mh b{color:var(--pet)!important}
.pot4{font:500 11px/1 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--pet)}
.po4{margin-top:48px;font-size:31px;line-height:1.62;white-space:nowrap;letter-spacing:-.03em;font-weight:300;color:var(--ink)}
.po4 span{display:block}.po4 .r1{padding-left:28px}.po4 .r2{padding-left:56px}.po4 i{font-style:italic;color:var(--pet)}
.ims{margin-top:32px}
.im{display:grid;grid-template-columns:1fr auto;column-gap:16px;align-items:center;padding:14px 0}
.im b{display:block;font-size:22px;line-height:1.15;font-weight:430;color:var(--pet)}
.im p{font:400 12.5px/1.4 Hk;color:#6A6760;margin-top:4px}
.im a{display:block;width:84px;text-align:center;border:1px solid var(--pet);color:var(--pet);border-radius:30px;padding:9px 0 8px;font:500 11.5px/1 Hk;text-decoration:none}
/* cor só nas letras · ferrugem */
:root{--tx:#9A5A2E}
.cv .lb.a,.hd2 span:last-child,.me7 i,.pg3 .rw span,.luh,.cx>span,.tbx .tgl,.qt3 span,.cm4 span,.im p+*{color:var(--tx)!important}
.pgpalco .lu i,.pgpista .lu i,.pg3 .rw i{color:var(--tx)!important}
.pgantes .mh b,.po3 i{color:var(--tx)!important}
/* rodada 4 */
:root{--tx:#C8402A}
.sg3{border-top:0!important;padding-top:0!important;margin-top:34px!important}
.pg3 .rw{padding:13px 0!important}.pg3 .rw nav a{width:104px}
.pg3 .rw{align-items:center!important}.pg3 .rw i{align-self:start;padding-top:2px}
.pgpalco .luh{margin-top:34px!important;padding-bottom:6px!important}
.pgpalco .luh,.pgpalco .lu,.pgpalco .lu.hi{grid-template-columns:56px 1fr 72px!important;column-gap:8px!important}
.pgpalco .luh span:last-child{text-align:center!important;letter-spacing:.1em}
.pgpalco .lu>a,.pgpalco .lu.hi>a{width:72px!important}
.pgantes .mh b{color:var(--ink)!important;font-style:normal!important;font-weight:430!important}
.pgantes .mh span{color:var(--tx)!important}
.pgantes .ld5{margin-top:12px!important;margin-bottom:8px}
.pgantes .mu{padding:9px 0!important}
.pot3{font-size:50px!important;letter-spacing:-.045em!important}
.po3{font-size:39px!important;line-height:1.05!important;margin-top:30px!important}
.qt3{position:static!important;margin-top:30px;padding-top:0!important}
.nm9{border-bottom:0!important;padding:9px 0!important}
.tbx .tc{display:grid;grid-template-columns:1fr 1fr;gap:2px 12px}
.tbx .tp{background:none!important;box-shadow:none!important;border-radius:0;padding:4px 0!important;text-align:left;font:400 12.5px/1.2 Hk!important;color:var(--ink)!important}
.tbx .tp.ok{color:var(--tx)!important}
.wm11{position:absolute;left:26px;right:26px;top:150px}.wm11 img{width:100%;display:block}.wm11 p{font:400 11px/1 Hk;color:#77736B;margin-top:14px}
.ct11{position:absolute;left:26px;right:26px;bottom:60px}
.ct11>span{display:block;font:500 9px/1 Hk;letter-spacing:.18em;text-transform:uppercase;color:var(--tx)}
.ct11>div{display:grid;grid-template-columns:1fr 1fr;margin-top:12px;gap:16px}
.ct11 p{font:400 11.5px/1.45 Hk;color:#77736B}.ct11 b{display:block;font:500 13px/1.3 Hk;color:var(--ink)}.ct11 a{display:block;color:var(--ink);text-decoration:none;margin-top:6px;font-size:12px}
/* rodada 5: capa e cartão */
.cv5{padding:30px 26px 0}
.cv5 .lb{color:var(--tx)!important}
.cv5 h1{font-size:66px;line-height:.92;letter-spacing:-.04em;font-weight:300;margin:12px 0 0 -3px}
.cvb5{position:absolute;left:26px;right:26px;bottom:34px;display:flex;justify-content:space-between;align-items:flex-end}
.cvb5 p{font:400 12px/1.45 Hk;color:#77736B}
.cvb5 p+p{text-align:right}.cvb5 b{font-weight:500;color:var(--ink)}
.me8{display:flex;align-items:center;gap:12px}
.me8 img{width:46px;height:46px;border-radius:50%;object-fit:cover;object-position:50% 40%;display:block;flex:none}
.me8 i{display:block;font:500 9px/1 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--tx);font-style:normal}
.me8 em{display:block;font:400 12.5px/1 Hk;color:#77736B;font-style:normal;margin-top:7px}
.sg3{align-items:flex-end!important;position:absolute;left:26px;right:26px;bottom:74px;margin:0!important}
.sg3 img{width:96px!important}
.sg3 p{margin-bottom:-3px}
/* rodada 6 */
:root{--tx:#B0313A}
.hd2{font:400 10px/1 Hk!important;letter-spacing:0!important;text-transform:none!important;color:#77736B}
.hd2 span:last-child{font-weight:500}
.ft2{font:400 10px/1 Hk!important;letter-spacing:0!important;text-transform:none!important;align-items:flex-end;padding-top:9px!important}
.ft2 span:first-child{display:flex;align-items:flex-end;gap:9px}
.ft2 img{height:15px;width:auto;display:block}
.ft2 span{line-height:1}
.pgpalco .lul{margin-top:26px}
:is(.pgpalco,.pgpista) .lu a{width:72px!important}
/* rodada 7 */
.ld6{font:400 18px/1.35 Hk;color:var(--ink);letter-spacing:-.01em;margin:12px 0 10px;max-width:330px;text-wrap:balance}
.pot3{font:500 31px/.96 Hk!important;letter-spacing:-.035em!important;text-transform:uppercase}
.pgpo .po3{font-size:42px!important;line-height:1.04!important;margin-top:28px!important}
.qt7{position:absolute;left:150px;right:26px;bottom:66px}
.qt7 p{font:400 13px/1.5 Hk;color:var(--ink);text-wrap:pretty}
.qt7 span{display:block;margin-top:8px;font:400 11.5px/1.3 Hk;color:var(--tx)}
.so8{display:grid;grid-template-columns:1fr 1fr;gap:20px 16px;margin-top:30px}
.so8 p,.en8 p{font:400 12px/1.4 Hk;color:#77736B}
.so8 b,.en8 b{display:block;font-size:19px;line-height:1.2;font-weight:400;color:var(--ink);margin-bottom:3px}
.ld8{font:400 18px/1.35 Hk;color:var(--ink);letter-spacing:-.01em;margin-top:44px;max-width:300px;text-wrap:balance}
.en8{margin-top:18px}
.en8>div{display:flex;justify-content:space-between;align-items:center;padding:9px 0}
.en8 a{flex:none;width:72px;text-align:center;border:1px solid #CFCAC1;border-radius:30px;padding:8px 0 7px;font:500 11px/1 Hk;color:var(--ink);text-decoration:none}
/* rodada 8 */
.pf9 p{font:400 12.5px/1.45 Hk!important}
.pf9 i{display:block;font:500 11px/1 Hk;font-style:normal;color:var(--tx);margin-bottom:4px}
.lgr{padding:10px 0!important}
.wm11{top:236px!important}
/* rodada 9: perfis um a um */
.tb9{padding:4px 14px 12px!important}
.tb9 .tgl{display:block;font:500 11px/1 Hk!important;letter-spacing:0!important;text-transform:none!important;color:var(--tx)!important;margin-top:10px!important}
.tb9 .tc{display:flex!important;flex-wrap:wrap;gap:5px!important;margin-top:6px}
.tb9 .tp{background:#fff!important;border:1px solid var(--ink)!important;border-radius:30px!important;padding:6px 10px 5px!important;font:400 11.5px/1 Hk!important;color:var(--ink)!important;cursor:pointer}
.tb9 .tp.ok{background:var(--ink)!important;color:#fff!important}
.tb9 .tp{padding:5px 9px 4px!important;font-size:11px!important}
.tb9 .tc{gap:4px!important;margin-top:5px}
.tb9 .tgl{margin-top:8px!important}
.pg .lgr{padding:7px 0!important}
/* rodada 10 */
.ft2 b{font-weight:400;color:inherit;margin-right:0}
.ft2 span:first-child{display:block!important}
.lg9{border:0!important;padding:0!important;display:grid;gap:6px}
.lg9 .lgr{border:1px solid #D9D5CD!important;border-radius:12px;padding:9px 10px 9px 14px!important}
/* rodada 11: sofisticação p9 */
.lg9 .lgr{border-color:#E4E0D9!important;border-radius:10px;padding:10px 10px 10px 16px!important}
.lg9 .lgr p{font:400 15.5px/1.32 News!important;letter-spacing:-.005em;color:var(--ink)}
.lg9 .lgr button{padding:7px 12px 6px!important;font-size:10.5px!important}
.tb9{border-color:#E4E0D9!important;border-radius:10px!important;padding:4px 16px 12px!important}
.tb9 .tp{border-color:#C9C4BB!important;font-size:11px!important}
.pg .cx>span{font:500 11px/1 Hk!important;letter-spacing:0!important;text-transform:none!important}
.lg9{gap:5px!important}
.lg9 .lgr{padding:8px 10px 8px 16px!important}
.lg9 .lgr p{font-size:15px!important;line-height:1.26!important}
.tb9 .tgl{margin-top:7px!important}
.tb9 .tc{margin-top:4px!important}
.pg .cx{margin-top:12px}
/* rodada 12: capa */
.tp12{padding:26px 26px 0}
.tp12 span{display:block;font:400 11.5px/1 Hk;color:var(--tx)}
.tp12 b{display:block;font-size:30px;line-height:1.05;font-weight:400;letter-spacing:-.02em;color:var(--ink);margin-top:6px}
.tp12+.ph{margin-top:20px!important}
.cvb5 img{width:92px;display:block;margin-bottom:2px}
.cv5{padding-top:24px!important}
.cv5 .lb{font:400 11.5px/1 Hk!important;letter-spacing:0!important;text-transform:none!important}
/* rodada 13: fechamento */
.h2f{font-size:54px;line-height:.98;letter-spacing:-.035em;font-weight:300;margin-left:-3px}
.ldf{font:400 17px/1.4 Hk;color:var(--ink);letter-spacing:-.01em;margin-top:18px;max-width:300px;text-wrap:balance}
.ctf{margin-top:40px}
.ctf>span{display:block;font:500 11px/1 Hk;color:var(--tx);margin-bottom:8px}
.ctf>div{display:flex;justify-content:space-between;align-items:center;padding:9px 0}
.ctf p{font:400 12px/1.4 Hk;color:#77736B}
.ctf b{display:block;font-size:19px;line-height:1.2;font-weight:400;color:var(--ink);margin-bottom:2px}
.ctf a{flex:none;width:90px;text-align:center;border:1px solid #CFCAC1;border-radius:30px;padding:8px 0 7px;font:500 11px/1 Hk;color:var(--ink);text-decoration:none}
.wmf{position:absolute;left:26px;right:26px;bottom:30px}
.wmf img{width:100%;display:block}
.wmf p{font:400 11px/1 Hk;color:#77736B;margin-top:12px}
html.st .wmf{bottom:56px}
/* rodada 14: fechamento como o do LÁ */
.la11>span{display:block;font:500 11px/1 Hk;color:var(--tx)}
.la11 h2{font-size:26px;line-height:1.15;font-weight:300;letter-spacing:-.015em;margin-top:10px;color:var(--ink)}
.pp11{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:30px}
.pp11 p{font:400 11.5px/1.5 Hk;color:#77736B}
.pp11 b{display:block;font-size:20px;line-height:1.2;font-weight:400;color:var(--ink);margin-bottom:2px}
.pp11 a,.wm12 a{display:block;margin-top:8px;font:500 12.5px/1 Hk;color:var(--tx);text-decoration:none}
.fl11{font:400 13px/1.5 Hk;color:var(--ink);margin-top:26px;max-width:320px}
.wm12{position:absolute;left:26px;bottom:44px}
.wm12 img{width:250px;display:block}
.wm12 a{margin-top:14px}
html.st .wm12{bottom:60px}
/* rodada 15 */
.la10{margin-top:30px}
.la10>span{display:block;font:500 11px/1 Hk;color:var(--tx)}
.la10 .pp11{margin-top:12px}
.la10 .fl11{margin-top:18px}
.pg10x .im{padding:10px 0!important}
.wm13{position:absolute;left:26px;right:26px;top:50%;transform:translateY(-50%)}
.wm13 img{width:100%;display:block}
.wm13 a{display:block;margin-top:18px;font:500 12.5px/1 Hk;color:var(--tx);text-decoration:none}
.pg10x .in{padding-top:34px!important}
.pg10x .ims{margin-top:20px!important}
.pg10x .la10{margin-top:26px}
/* rodada 16 */
.wm14{position:absolute;left:26px;right:26px;top:236px}
.wm14 img{width:100%;display:block}
.wm14 p{font:400 11px/1 Hk;color:#77736B;margin-top:14px}
.ct14{position:absolute;left:26px;right:26px;bottom:52px;margin:0!important}
html.st .ct14{bottom:66px}
.ct15{position:absolute;left:26px;right:26px;bottom:56px}
.ct15 p{display:flex;align-items:baseline;gap:6px;font:400 12px/1 Hk;color:#77736B;padding:7px 0}
.ct15 b{font-weight:500;color:var(--ink);font-size:12.5px}
.ct15 a{margin-left:auto;font:500 12px/1 Hk;color:var(--tx);text-decoration:none}
html.st .ct15{bottom:70px}
html.st .fc{bottom:70px}
/* rodada 17: assinatura única */
.as16{width:124px}
.as16 img{width:124px!important;display:block;margin:0!important}
.as16 span{display:block;font:400 7.9px/1 Hk;color:#77736B;margin-top:7px;white-space:nowrap}
.fx img{width:150px}
.fx p{font-size:9.5px}
.sg3 p{margin-bottom:0!important}
/* fechamento: estudo final */
.fim-m{position:absolute;left:26px;top:262px}
.fim-m img{width:236px;display:block;margin-left:-1px}
.fim-m p{font:400 11px/1 Hk;color:#77736B;margin-top:14px}
.fim-c{position:absolute;left:26px;right:26px;bottom:48px}
.fim-c span{display:block;font:500 11px/1 Hk;color:var(--tx);margin-bottom:10px}
.fim-c a{display:grid;grid-template-columns:112px 1fr auto;align-items:baseline;padding:6px 0;text-decoration:none;font:400 12px/1.2 Hk}
.fim-c b{font-weight:500;color:var(--ink)}
.fim-c i{font-style:normal;color:#77736B}
.fim-c em{font-style:normal;color:var(--ink);font-variant-numeric:tabular-nums}
html.st .fim-c{bottom:64px}
/* capa: marca no alto, como assinatura de quem entrega */
.tp12 img{width:78px;display:block;margin-bottom:5px}
.tp12 b{font-size:42px!important;line-height:1!important;letter-spacing:-.025em!important;margin-top:6px!important;margin-left:-2px}
.tp12{padding-top:24px!important}
.lg18{position:absolute;left:0;right:0;bottom:28px;text-align:center}
.lg18 img{width:64px;display:inline-block}
html.st .lg18{bottom:30px}
/* fechamento como o do LÁ */
.la19{position:absolute;left:26px;right:26px;top:400px}
.la19>span{display:block;font:500 11px/1 Hk;color:#77736B}
.la19>div{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.la19 p{font:400 11px/1.5 Hk;color:#77736B}
.la19 b{display:block;font-size:17px;line-height:1.2;font-weight:400;color:var(--ink);margin-bottom:2px}
.la19 a{display:block;margin-top:6px;font:500 12px/1 Hk;color:var(--tx);text-decoration:none}
.wm19{position:absolute;left:26px;bottom:44px}
.wm19 img{width:230px;display:block}
.wm19 a{display:block;margin-top:12px;font:500 11.5px/1 Hk;color:var(--tx);text-decoration:none}
html.st .wm19{bottom:60px}
/* p2: assinatura do e-mail */
.sg20{position:absolute;left:26px;right:26px;bottom:62px}
.sg20 img{width:72px;display:block}
.sg20g{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}
.sg20g p{font:400 10.5px/1.5 Hk;color:#77736B}
.sg20g b{display:block;font:500 12px/1.4 Hk;color:var(--ink)}
.sg20g a{display:block;color:var(--ink);text-decoration:none}
.sg20f{font:400 10.5px/1 Hk;color:#77736B;margin-top:12px}
.sg20f a{color:#77736B;text-decoration:none}
/* p2: assinatura desenhada */
.sg21{position:absolute;left:26px;right:26px;bottom:58px}
.sg21g{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.sg21g p{font:400 10.5px/1.55 Hk;color:#77736B}
.sg21g b{display:block;font-size:19px;line-height:1.1;font-weight:400;color:var(--ink);margin-bottom:5px}
.sg21g i{display:block;font:500 10.5px/1.3 Hk;font-style:normal;color:var(--tx);margin-bottom:5px}
.sg21g a{display:block;color:#77736B;text-decoration:none}
.sg21f{display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px}
.sg21f img{width:64px;display:block}
.sg21f p{font:400 10px/1 Hk;color:#77736B;margin-bottom:1px}
.sg21f a{color:#77736B;text-decoration:none}
.sg22{font-size:16px;line-height:1.3;font-weight:400;color:var(--ink);margin-top:26px;letter-spacing:-.01em}
.cmr3{display:flex;gap:12px;align-items:baseline;margin-top:16px;font:400 13px/1.4 Hk;color:#2B2A27}.cmr3 span{font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft)}
.cmr2{position:absolute;left:26px;right:26px;bottom:60px;font:400 13px/1.4 Hk;color:#2B2A27}.cmr2 span{display:block;font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
.cmr{margin-top:16px;font:400 14px/1.4 Hk;color:#2B2A27}.cmr span{display:inline-block;font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin-right:12px}.blk span,.blk2 span{display:block;font:500 9.5px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin-bottom:8px}.blk p,.blk2 p{font:400 15.5px/1.45 Hk;color:#2B2A27}.blk b{font-weight:500}
.blk2{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:26px}.blk2 p{font-size:14.5px;color:#55534E;text-wrap:pretty}
.acts2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}.act2{display:block;text-align:center;border:1px solid #CFCAC1;border-radius:30px;padding:12px 0 11px;font:500 12.5px/1 Hk;color:var(--ink)}
.acts{display:flex;gap:8px;margin:12px 0 0 104px}.act{display:inline-block;border:1px solid #CFCAC1;border-radius:30px;padding:10px 15px 9px;font:500 12.5px/1 Hk;color:var(--ink);white-space:nowrap}
.pg3 .kv{grid-template-columns:96px 1fr}
.h2c,.h2b,.h2m,.h2r{margin-left:-3px!important}
.h2b{font-size:56px!important;line-height:.98!important;letter-spacing:-.035em!important;margin-top:28px!important}
.wm4{display:block;width:84px;margin-top:26px}
.tmd{font:400 15px/1.62 Hk!important;color:#55534E!important}.tmd b{color:var(--ink)}.tmd b{font-weight:500}
.go2{position:absolute;left:26px;right:26px;bottom:60px;font:400 12px/1 Hk;letter-spacing:.02em;color:var(--soft)}.go2 b{font-weight:500;color:var(--ink);margin-left:6px}
body.pdf .go2{display:none}
.me6 img{padding:5px;border:1px solid #D9D5CD;background:#fff;width:116px!important;height:116px!important}
.me6 .lbl{display:block;font:500 9.5px/1 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--soft);font-style:normal;margin-bottom:9px}
.me6 em{display:inline-block!important;border:1px solid #D9D5CD;border-radius:30px;padding:7px 13px 6px;margin-top:12px!important;color:var(--ink)!important;font:500 12px/1 Hk!important}
.go{position:absolute;left:26px;bottom:58px;display:inline-block;border:1px solid var(--ink);border-radius:30px;padding:12px 20px 11px;font:500 12.5px/1 Hk;letter-spacing:.02em;color:var(--ink)}.go b{font-weight:500;margin-left:4px}
@media print{.go{display:none}}body.pdf .go{display:none}
.tx3{font:400 15.5px/1.6 Hk;color:#4A4843;max-width:353px;text-wrap:pretty}.tx3 b{font-weight:500;color:var(--ink)}
.me6{display:flex;align-items:center;gap:20px}.me6 img{width:104px;height:104px;border-radius:50%;object-fit:cover;object-position:50% 40%;flex:none}.me6 b{display:block;font-size:25px;line-height:1.1}.me6 em{display:block;font:500 12.5px/1 Hk;color:var(--soft);margin-top:8px;font-style:normal}
.h2m{font-size:56px!important;line-height:.98!important;letter-spacing:-.035em!important;margin-top:48px!important}
.wm2{position:absolute;left:26px;bottom:60px;width:96px}
.h2x{font-size:78px!important;line-height:.94!important;letter-spacing:-.045em!important;margin-top:4px!important}
.h2x .inl{display:inline-block;width:150px;height:72px;border-radius:40px;object-fit:cover;object-position:50% 52%;vertical-align:-2px}
.me5{display:block;font:500 12.5px/1.3 Hk;color:var(--soft);margin-top:18px;letter-spacing:.02em}
.tx2{font:400 17px/1.5 Hk;color:#3F3E3B;margin-top:34px;max-width:330px}.tx2 b{font-weight:500;color:var(--ink)}
.me4{display:block}.me4 img{width:200px;height:240px;object-fit:cover;object-position:50% 35%}.me4 span{display:block;font:400 11.5px/1.3 Hk;color:var(--soft);margin-top:10px}.me4 b{font-weight:500;color:var(--ink)}
.me3{display:flex;align-items:center;gap:18px}.me3 img{width:112px;height:112px;border-radius:50%;object-fit:cover;flex:none}.me3 b{display:block;font-size:24px;line-height:1.1}.me3 em{display:block;font:500 12.5px/1 Hk;color:var(--acc);margin-top:8px;font-style:normal}
.h2g{font-size:48px!important;line-height:.98!important;margin-top:26px!important}
.me{display:flex;align-items:center;gap:14px}
.me img{width:60px;height:60px;border-radius:50%;object-fit:cover}
.me b{display:block;font-size:17px}.me em{display:block;font:italic 500 8.5px/1 Hk;color:var(--acc);margin-top:5px;font-style:normal}
.wm{position:absolute;left:30px;bottom:72px;width:104px}
.me2 img{width:168px;height:168px;border-radius:50%;object-fit:cover}
.me2t{display:block;margin-top:16px}.me2t b{display:block;font-size:22px}.me2t em{display:block;font:500 12px/1 Hk;color:var(--acc);margin-top:6px;font-style:normal}
.mf{font-size:15.5px;line-height:1.48;margin-top:12px;color:#2A2926;max-width:340px}
.mf.a{color:var(--acc)}
/* chegada */
.sub{font-size:19px;margin-top:10px}
.lead{font-size:16px;line-height:1.35;margin-top:14px}
.tg{font-style:italic;font-size:18px;color:var(--acc);margin-top:12px}
.kv{display:grid;grid-template-columns:96px 1fr;gap:8px;margin-top:13px;align-items:baseline}
.kv span{font:500 10px/1.6 Hk;letter-spacing:.16em;text-transform:uppercase;color:var(--acc)}
.kv p{font:400 15.5px/1.45 Hk;color:#3A3936}
.bt{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;margin-top:20px}
.pill{display:inline-block;background:var(--acc);color:#fff;font:500 13px/1 Hk;padding:13px 20px;border-radius:30px}
.ln{font:500 13px/1 Hk;color:var(--acc)}
.nt{font:400 13px/1.45 Hk;color:#6E6B64;margin-top:14px}
.ix{margin-top:8px}
.ix a{display:block;font:300 13.5px/1.9 News;color:var(--ink)}
.ix i{font:italic 300 13px/1 News;color:var(--acc);display:inline-block;width:30px}
/* história */
.q{font-style:italic;font-size:17.5px;line-height:1.35;margin-top:20px;color:var(--acc);max-width:320px}
.qa{font:italic 300 12px/1 News;margin-top:12px}
.qa span{font:500 6.5px/1 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--soft);font-style:normal;margin-left:8px}
/* palco */
.gp{margin-top:12px;margin-bottom:1px}
.at{display:grid;grid-template-columns:58px 1fr;gap:6px;padding:4px 0;align-items:start}
.at i{font:italic 300 17px/1.3 News;color:var(--acc);padding-top:2px}
.at .nm{display:flex;align-items:center;justify-content:space-between;gap:10px}
.at b{display:block;font-size:20px;line-height:1.2}
.at em{display:block;font:400 14.5px/1.35 Hk;color:#5A5852;font-style:normal}
.at .sp{flex:none;font:500 9.5px/1 Hk;color:var(--ink);border:1px solid #D6D2CA;border-radius:30px;padding:8px 12px}
/* curiosidades */
.cu{display:grid;grid-template-columns:32px 1fr;margin-top:12px}
.cu i{font:italic 300 16px/1.3 News;color:var(--acc)}
.cu b{font-size:20px;line-height:1.2;display:block}
.cu p{font:400 15.5px/1.45 Hk;color:#5A5852;margin-top:3px}
.cu{margin-top:18px}
.ob{display:inline-block;margin-top:10px;border:1px solid var(--acc);color:var(--acc);border-radius:30px;padding:12px 18px;font:500 13px/1 Hk}
.tg2 a{display:inline-block;padding:2px 0}
.ct1 b{display:block;font-size:24px;margin-top:8px}.ct1 span{display:block;font:400 12px/1.4 Hk;color:var(--soft);margin-top:3px}.ct1 .pill{margin-top:12px}
.ct2{font:400 13px/1.5 Hk;color:#6E6B64;margin-top:18px}.ct2 a{color:var(--acc);font-weight:500}
.mi{font-style:italic;font-size:17px;margin-top:16px;line-height:1.2}
.mt{font:400 13px/1.6 Hk;color:#3F3E3B;margin-top:4px;max-width:340px}
.nm2{margin-top:12px}.nm2 span{display:block;font:500 7.5px/1.5 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--acc)}.nm2 b{display:block;font-size:24px;line-height:1.15;letter-spacing:-.01em}
.ix a{display:block;font:300 15px/1.45 News;color:var(--ink)}
.kv.cw{margin-top:13px}.kv.cw b{display:block;font-size:16px;color:var(--ink);margin-bottom:2px}.kv.cw .ln{font-size:9.5px}
.cw2{margin-top:16px}.cw2 b{display:block;font-size:19px;line-height:1.2}.cw2 span{display:block;font:500 7.5px/1.6 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--acc);margin-top:3px}.cw2 p{font:400 12.5px/1.5 Hk;color:#3F3E3B;margin-top:3px}.cw2 .ln{display:inline-block;margin-top:4px}
.po{position:absolute;left:28px;right:20px;top:200px;font-size:45px;line-height:1.02;letter-spacing:-.03em;color:var(--ink)}.po i{font-style:italic;color:var(--acc)}
.pot{position:absolute;left:28px;right:20px;top:44px;font:500 44px/.92 Hk;letter-spacing:-.035em;text-transform:uppercase;color:var(--acc)}
.pol{position:absolute;left:30px;right:30px;bottom:58px}.pol p{font:400 12px/1.6 Hk;color:var(--soft)}.pol a{color:var(--acc);font-weight:500;margin-left:4px}
/* postar */
.kv.cp{margin-top:18px}
.kv.cp .big{font-size:18px;line-height:1.3;color:var(--ink)}
.kv.cp .big.a{color:var(--acc)}
.kv.cp button{margin-top:8px;background:none;border:0;border-bottom:1px solid var(--acc);color:var(--acc);font:500 8.5px/1 Hk;padding:0 0 3px;cursor:pointer}
.kv.cp button.ok{border-color:var(--ink);color:var(--ink)}
/* depois */
.ct{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px}
.ct b{display:block;font-size:16px}
.ct span{display:block;font:400 8.5px/1.4 Hk;color:var(--soft);margin-top:3px}
.ct a{display:inline-block;font:500 9px/1 Hk;color:var(--acc);margin-top:7px}
.sig{position:absolute;left:30px;bottom:74px}
.sig img{width:168px}
.sig p{font:400 11px/1 Hk;color:#6b6b6b;margin-top:9px}
/* rodapé com o rostinho */
.ft{position:absolute;left:30px;right:30px;bottom:20px;display:flex;align-items:center;justify-content:space-between;gap:14px;font:500 9px/1 Hk;letter-spacing:.22em;text-transform:uppercase;color:var(--soft)}
.ft .tr{position:relative;flex:1;height:1px;background:var(--line)}
.ft .tr i{position:absolute;left:0;top:0;height:1px;background:var(--ink)}
.ft .tr b{position:absolute;top:-13px;max-left:0;width:26px;height:26px;margin-left:-13px;border-radius:50%;overflow:hidden;border:2px solid #fff;box-shadow:0 0 0 1px #CFCBC3}
.ft .tr b img{width:100%;height:100%;object-fit:cover}
@media print{html,body{background:#fff;padding:0}.pw{margin:0;box-shadow:none;width:405px;height:720px;page-break-after:always}.pg{transform:none}}
body.pdf{background:#fff;padding:0}body.pdf .pw{margin:0;box-shadow:none}
/* modo story: uma página inteira por vez, toque para passar */
html.st,html.st body{height:100%;overflow:hidden;background:#fff;padding:0;margin:0}
html.st .pw{position:fixed;left:50%;top:50%;margin:0;box-shadow:none;transform:translate(-50%,-50%);display:none}
html.st .pw.on{display:block}
.bars{position:fixed;left:10px;right:10px;top:calc(8px + env(safe-area-inset-top));display:none;gap:4px;z-index:9}
html.st .bars{display:flex}
.bars i{flex:1;height:2px;border-radius:2px;background:rgba(0,0,0,.14)}
.bars i.d{background:var(--acc)}
.hint{position:fixed;left:0;right:0;bottom:calc(14px + env(safe-area-inset-bottom));text-align:center;font:600 10px/1 Hk;letter-spacing:.2em;text-transform:uppercase;color:#fff;z-index:9;display:none;text-shadow:0 1px 6px rgba(0,0,0,.5);pointer-events:none}
html.st .hint{display:none}
html.st .ft span:last-child{visibility:hidden}
.nxt{position:fixed;right:0;bottom:0;z-index:9;display:none;padding:14px 18px calc(14px + env(safe-area-inset-bottom));font:600 11px/1 Hk;letter-spacing:.16em;text-transform:uppercase;color:var(--acc);pointer-events:none}
html.st .nxt{display:block}
.nxt{font:500 12px/1 Hk!important;letter-spacing:0!important;text-transform:none!important;padding-right:26px!important}
html.st .cvb5{bottom:54px}
@media print{.bars,.hint,.nxt{display:none!important}}

/* 12/12 15h50 · fantástico mundo com foto · contracapa como a do Hilton */
.wm20{position:absolute;left:0;right:0;top:250px;text-align:center}
.wm20 img{width:236px;display:block;margin:0 auto}
.wm20 p{font:400 11.5px/1 Hk;color:#77736B;margin-top:16px}
.pgfim .la19{top:auto;bottom:54px}
.pgfim .la19>span{text-align:center}
.pgfim .la19>div{text-align:center;margin-top:18px}
/* 12/12 16h · revisão fina: quebras de linha equilibradas, sem palavra sozinha */
.lgr p,.im p{text-wrap:balance}
/* PDF: Copiar abre o guia online; @ abre o perfil */
.lgr a.bt{margin:0!important;display:inline-flex;align-items:center;align-self:center;justify-self:end;background:var(--ink);color:#fff;border-radius:30px;padding:7px 12px 6px;font:500 10.5px/1 Hk;text-decoration:none}
a.tp{margin:0!important;display:inline-flex;align-items:center;text-decoration:none;vertical-align:top}
/* 12/12 16h · fechamento: ficha da assessoria no pé, como expediente de revista */
.fim2{position:absolute;left:26px;right:26px;bottom:44px;text-align:center}
.fl{display:block;font:400 10.5px/1 Hk;color:#77736B}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.fg b{display:block;font-size:19px;line-height:1.15;font-weight:400;color:var(--ink);letter-spacing:-.01em}
.fg i{display:block;font:400 10.5px/1.3 Hk;font-style:normal;color:#77736B;margin-top:4px}
.fg a{display:block;font:400 11px/1.3 Hk;color:var(--ink);text-decoration:none;margin-top:8px}
.fg a+a{margin-top:3px}
/* computador: tracinhos e "toque para abrir" na largura da página, com respiro em cima e embaixo */
html.st .bars{left:50%;right:auto;width:calc(405px * var(--s) - 20px);transform:translateX(-50%)}
html.st .nxt{right:max(0px, calc(50vw - 202.5px * var(--s)))}
/* capa: a capa antiga (foto da festa na rua em cima, título no branco), foto mais fechada */
.cxph{height:452px}
.cxph img{width:var(--cw,132%)!important;max-width:none;margin-left:var(--cl,-32%);object-position:50% var(--cy,22%)}
.cx1{text-align:center;padding-top:30px}
.cx1>span{display:block;font:400 11.5px/1 Hk;color:var(--tx)}
.cx1 h1{font-size:44px;line-height:1;letter-spacing:-.025em;margin-top:12px;font-weight:300;color:var(--ink)}
.cxt{font-style:italic;font-size:15px;color:var(--tx);margin-top:12px}
.cxd{font:400 11.5px/1 Hk;color:#4A4843;margin-top:14px}
.cxf{position:absolute;left:0;right:0;bottom:28px;text-align:center;font-size:16px;line-height:1;color:var(--ink)}
/* 12/12 16h20 · capa da pessoa, carinha andando, abertura com movimento, assinatura sem fios */
.pgme .in{text-align:center}
.me9 img{width:132px;height:132px;border-radius:50%;object-fit:cover;object-position:50% 35%;display:block;margin:0 auto}
.me9 i{display:block;font:400 11.5px/1 Hk;font-style:normal;color:var(--tx);margin-top:16px}
.me9 em{display:block;font:400 11.5px/1 Hk;font-style:normal;color:#77736B;margin-top:6px}
.pgme .h2b{font-size:44px!important;line-height:1!important;letter-spacing:-.03em!important;margin:18px 0 0!important}
.pgme .ld{font-size:16.5px;line-height:1.4;margin:16px auto 0;max-width:330px}
.pgme .bd{font-size:13.5px;line-height:1.6;margin:12px auto 0;max-width:340px}
.pgme .sg22{margin-top:18px}
.fim2 .fl{text-align:center}
.fim2 .fg{grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.wm20{top:236px}
/* carinha que anda */
html.st .bars{display:block!important;height:26px;top:calc(9px + env(safe-area-inset-top));transition:opacity .4s}
html.st .bars.off{opacity:0}
.bars .tr,.bars .pr{position:absolute;left:0;top:12px;height:1px;background:rgba(0,0,0,.12);right:0}
.bars .pr{right:auto;width:calc(var(--p,0)*100%);background:var(--ink);transition:width .55s cubic-bezier(.2,.7,.2,1)}
.bars .face{position:absolute;top:0;left:calc(var(--p,0)*(100% - 25px));width:25px;height:25px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px #fff;transition:left .55s cubic-bezier(.2,.7,.2,1)}
html.st .pw{top:calc(50% + 15px)}
/* movimento: cada página entra suave; a capa respira */
html.st .pw.on{animation:pgin .45s ease both}
@keyframes pgin{from{opacity:0}to{opacity:1}}
html.st .pw.on .cxph img{animation:kb 7s ease-out both}
@keyframes kb{from{transform:scale(1.12)}to{transform:scale(1)}}
html.st .pw.on .cx1>*,html.st .pw.on .cxf{animation:up .9s cubic-bezier(.2,.7,.2,1) both}
html.st .pw.on .cx1>*:nth-child(1){animation-delay:.35s}
html.st .pw.on .cx1>*:nth-child(2){animation-delay:.5s}
html.st .pw.on .cx1>*:nth-child(3){animation-delay:.7s}
html.st .pw.on .cx1>*:nth-child(4){animation-delay:.85s}
html.st .pw.on .cxf{animation-delay:1.05s}
@keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){html.st .pw.on,html.st .pw.on *{animation:none!important}.bars .pr,.bars .face{transition:none}}
/* 16h25 · nome do convidado grande na capa; página 2 alinhada à esquerda; ficha final equilibrada */
.cxph{position:relative}
.cxph:after{content:"";position:absolute;left:0;right:0;bottom:0;height:46%;background:linear-gradient(to top,rgba(0,0,0,.62),rgba(0,0,0,0))}
.cxn{position:absolute;left:26px;right:26px;bottom:22px;z-index:1;color:#fff}
.cxn span{display:block;font:400 12px/1 Hk;letter-spacing:.01em;opacity:.9}
.cxn b{display:block;font-size:40px;line-height:1.02;font-weight:300;letter-spacing:-.025em;margin-top:8px}
.cx1{padding-top:26px}
html.st .pw.on .cxn{animation:up 1s cubic-bezier(.2,.7,.2,1) .25s both}
.pgme .in{text-align:left}
.me9 img{width:112px;height:112px;margin:0}
.me9 i{margin-top:14px}
.pgme .h2b{font-size:50px!important;line-height:.98!important;margin:16px 0 0 -3px!important}
.pgme .ld{font-size:18px;line-height:1.38;margin:18px 0 0;max-width:340px}
.pgme .bd{font-size:14px;line-height:1.6;margin:12px 0 0;max-width:340px}
.fim2{left:50%!important;right:auto!important;width:300px;transform:translateX(-50%);text-align:left!important}
.fim2 .fg{grid-template-columns:150px 150px!important;gap:0!important;margin-top:0!important}
.fim2 .fg b{font-size:17px!important}
.fim2 .fg a{font-size:10.5px!important}
/* 16h30 · navegação clara e PDF do guia */
.fnx{color:var(--ink)!important;font-weight:500}
.coach{position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translate(-50%,12px);z-index:10;background:var(--ink);color:#fff;font:400 12.5px/1.3 Hk;padding:11px 16px;border-radius:30px;white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .4s,transform .4s}
.coach.in{opacity:1;transform:translate(-50%,0)}
'''

JS = '''<div class="bars"></div><div class="hint">Toque para passar →</div><div class="nxt">Próxima →</div><script>
(function(){
 var pdf=/[?&]pdf/.test(location.search);if(pdf){document.body.classList.add('pdf');var G=document.body.dataset.g||'';[].forEach.call(document.querySelectorAll('.impdf'),function(x){x.parentNode.removeChild(x)});[].forEach.call(document.querySelectorAll('.lgr button'),function(b){b.parentNode.removeChild(b)});[].forEach.call(document.querySelectorAll('.tb9 .tp'),function(b){var a=document.createElement('a');a.href='https://instagram.com/'+b.dataset.t.slice(1);a.className='tp';a.textContent=b.textContent;b.parentNode.replaceChild(a,b)});[].forEach.call(document.querySelectorAll('.cx>span'),function(x){if(/^Legendas/.test(x.textContent))x.textContent='Legendas · segure o dedo no texto para copiar';if(/^Perfis/.test(x.textContent))x.textContent='Perfis · toque no @ para abrir o perfil'});return}
 var H=document.documentElement;H.classList.add('st');
 var P=[].slice.call(document.querySelectorAll('.pw')),n=P.length,i=0;
 var B=document.querySelector('.bars');var F=document.body.dataset.f;B.innerHTML='<b class="tr"></b><b class="pr"></b>'+(F?'<img class="face" alt="" src="'+F+'">':'');
 var hint=document.querySelector('.hint'),nx=document.querySelector('.nxt');P.forEach(function(p,k){var f=p.querySelector('.ft2 span:last-child');if(f&&k<n-1){f.textContent='Próxima →';f.className='fnx'}});var co=document.createElement('div');co.className='coach';co.textContent='Toque à direita para avançar e à esquerda para voltar';document.body.appendChild(co);var cs=0;
 function fit(){var w=window.innerWidth,h=window.innerHeight;var m=w>h?64:46;var s=Math.min(w/405,(h-m)/720);H.style.setProperty('--s',s)}
 function show(j){i=Math.max(0,Math.min(n-1,j));P.forEach(function(p,k){p.classList.toggle('on',k===i)});B.style.setProperty('--p',n>1?i/(n-1):0);B.classList.toggle('off',i===0);nx.style.display=(i===0)?'':'none';if(i===1&&!cs){cs=1;co.classList.add('in');setTimeout(function(){co.classList.remove('in')},4200)}nx.textContent=i===0?'Toque para abrir →':'Próxima →';try{history.replaceState(null,'','#'+(i+1))}catch(e){}}
 fit();window.addEventListener('resize',fit);
 var m=parseInt((location.hash||'').slice(1),10);show(m>0?m-1:0);
 document.addEventListener('click',function(ev){var cb=ev.target.closest('.cpr button,.cxb button,.hb,.mkb,.tp,.lgr button');if(cb){try{navigator.clipboard.writeText(cb.dataset.t)}catch(e){}if(!cb.classList.contains('hb')&&!cb.classList.contains('tp'))cb.textContent='Copiado';cb.classList.add('ok');return}if(ev.target.closest('a,button'))return;var x=ev.clientX/window.innerWidth;show(x<0.3?i-1:i+1)});
 var sx=null;document.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
 document.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50){show(dx<0?i+1:i-1);e.preventDefault()}sx=null});
 window.addEventListener('hashchange',function(){var m=parseInt((location.hash||'').replace(/[^0-9]/g,''),10);if(m>0&&m-1!==i)show(m-1)});
 document.addEventListener('keydown',function(k){if(k.key==='ArrowRight'||k.key===' ')show(i+1);if(k.key==='ArrowLeft')show(i-1)});
})();
</script>'''

def build(nome, primeiro, handle, foto, out, fem=True):
    pages = ''.join(f'<div class="pw">{p}</div>' for p in page(nome, primeiro, handle, foto, fem))
    doc = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Guia do convidado · Dez anos de Chosen · {e(primeiro)}</title>
<meta name="robots" content="noindex"><meta name="theme-color" content="#ffffff">
<meta property="og:title" content="{e(primeiro)}, hoje é dia de festa"><meta property="og:description" content="Seu guia dos dez anos da Chosen.">
<meta property="og:image" content="https://xarao.com.br/chosen10anos/img/rua.jpg">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>{CSS}</style></head><body data-g="https://xarao.com.br/chosen10anos/{os.path.basename(os.path.dirname(os.path.abspath(out)))}/" data-f="{(("../convidados/"+foto) if foto else "")}">{pages}{JS}</body></html>'''
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)

if __name__ == '__main__':
    build("Duda Buchmann", "Duda", "dudabuchmann", "dudabuchmann.jpg", sys.argv[1])
