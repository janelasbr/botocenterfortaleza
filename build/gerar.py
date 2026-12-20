"""Gera as páginas HTML do site Botocenter Fortaleza a partir de dados.py."""
import json, os, html
from urllib.parse import quote
from dados import *

RAIZ = os.path.join(os.path.dirname(__file__), "..")
esc = html.escape

# ---------- ícones ----------
IC = {
 "whats": '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.7l-.4-.3-3.8 1.2 1.2-3.7-.3-.4A10.4 10.4 0 0 1 5.4 15.8C5.4 10 10.2 5.4 16 5.4S26.6 10 26.6 15.8 21.8 26.4 16 26.4zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.8 5.1 2.8 1.1 3.4.9 4 .8.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>',
 "insta": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM21.9 7c-.1-1.6-.4-3-1.6-4.2C19.1 1.6 17.7 1.2 16 1.1 14.4 1 9.6 1 8 1.1 6.3 1.2 4.9 1.6 3.7 2.8S2.2 5.4 2.1 7C2 8.6 2 13.4 2.1 15c.1 1.7.4 3.1 1.6 4.3s2.6 1.5 4.3 1.6c1.6.1 6.4.1 8 0 1.7-.1 3.1-.4 4.3-1.6s1.5-2.6 1.6-4.3c.1-1.6.1-6.4 0-8zm-2.1 10.7c-.3.9-1 1.6-1.9 1.9-1.3.5-4.5.4-5.9.4s-4.6.1-5.9-.4c-.9-.3-1.6-1-1.9-1.9-.5-1.3-.4-4.5-.4-5.9s-.1-4.6.4-5.9c.3-.9 1-1.6 1.9-1.9C7.4 3.5 10.6 3.6 12 3.6s4.6-.1 5.9.4c.9.3 1.6 1 1.9 1.9.5 1.3.4 4.5.4 5.9s.1 4.6-.4 5.9z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true" width="16" height="16"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>',
}

IC["tiktok"] = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.7a5.7 5.7 0 1 0 4.9 5.7V9.1a7.3 7.3 0 0 0 4.3 1.4V7.4a4.3 4.3 0 0 1-3.2-1.6z"/></svg>'
IC["email"] = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4.2-8 5-8-5V6l8 5 8-5z"/></svg>'
ESTRELA = '<span class="estrela" aria-hidden="true">★</span>'


def maps_q(u):
    return f"Botocenter {u['nome']}, {u['rua']}, {u['bairro']}, {u['cidade']} - CE"

def link_rota(u):
    return "https://www.google.com/maps/search/?api=1&query=" + quote(maps_q(u))

def link_waze(u):
    return "https://waze.com/ul?q=" + quote(f"{u['rua']}, {u['bairro']}, {u['cidade']}") + "&navigate=yes"

POS = {FOTOS['pexels_cachos']: 'background-position:center 30%', FOTOS['pexels_sorriso']: 'background-position:center 25%', FOTOS['toxina']: 'background-position:center 15%', FOTOS['loja_modelo']: 'background-position:center 30%', FOTOS['preenchimento']: 'background-position:8% center', FOTOS['mandibula']: 'background-position:80% center', FOTOS['perfil']: 'background-position:84% center'}
TA = f"{TOTAL_AVALS:,}".replace(",", ".")
TA_RED = f"{TOTAL_AVALS // 100 * 100:,}".replace(",", ".")

def media_txt():
    return f"{MEDIA:.1f}".replace(".", ",")


# ---------- partes comuns ----------
def head(titulo, descricao, p, canon, extra=""):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descricao)}">
<link rel="canonical" href="{SITE_URL}{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descricao)}">
<meta property="og:image" content="{FOTOS['loja']}">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#42857A">
<link rel="icon" type="image/png" sizes="32x32" href="{p}assets/icons/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="{p}assets/icons/apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<meta name="apple-mobile-web-app-title" content="Botocenter">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/css/style.css">
<!-- Google Analytics 4 e Meta Pixel: colar aqui os códigos quando as contas existirem -->
{extra}
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
"""

def menu(p, inicio=False):
    a = "" if inicio else f"{p}index.html"
    return f"""<header class="topo">
  <div class="menu">
    <a class="logo" href="{p}index.html" aria-label="Botocenter Fortaleza — início"><img src="{FOTOS['logo']}" alt="Botocenter" width="180" height="26"></a>
    <nav aria-label="Menu principal" id="menu-principal">
      <ul>
        <li><a href="{a}#procedimentos">Procedimentos</a></li>
        <li><a href="{a}#unidades">Unidades</a></li>
        <li><a href="{a}#como-funciona">Como funciona</a></li>
        <li><a href="{a}#duvidas">Dúvidas</a></li>
        <li><a href="{a}#contato">Contato</a></li>
      </ul>
    </nav>
    <a href="#agendar" class="btn btn-primario btn-sm" data-agendar>Agendar avaliação gratuita</a>
    <button class="hamb" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu-principal"><span></span><span></span><span></span></button>
  </div>
</header>
"""

def form_campos(pref, titulo="Agende sua avaliação gratuita"):
    ops_u = "".join(f'<option value="{esc(u["nome"])}">{esc(u["nome"])} — {esc(u["bairro"])}</option>' for u in UNIDADES)
    ops_p = "".join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in PROC_OPCOES)
    return f"""<form class="form form-agendar" novalidate>
  <h3 id="{pref}-titulo">{titulo}</h3>
  <p style="font-size:.88rem;margin-top:-6px">Preencha e continue no WhatsApp. Nossa equipe confirma data e horário.</p>
  <div class="campo"><label for="{pref}-nome">Nome</label><input id="{pref}-nome" name="nome" autocomplete="name" required></div>
  <div class="duas">
    <div class="campo"><label for="{pref}-tel">Telefone / WhatsApp</label><input id="{pref}-tel" name="telefone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(85) 9XXXX-XXXX" required></div>
    <div class="campo"><label for="{pref}-uni">Unidade de preferência</label><select id="{pref}-uni" name="unidade" required><option value="">Escolha</option>{ops_u}<option value="Tanto faz">Tanto faz</option></select></div>
  </div>
  <div class="campo"><label for="{pref}-proc">Procedimento de interesse</label><select id="{pref}-proc" name="procedimento"><option value="">Escolha (opcional)</option>{ops_p}</select></div>
  <fieldset class="campo"><legend>Você já fez procedimento injetável facial?</legend>
    <div class="opcoes">
      <label><input type="radio" name="experiencia" value="Será minha primeira aplicação"><span>Será a primeira vez</span></label>
      <label><input type="radio" name="experiencia" value="Quero fazer a manutenção"><span>Quero fazer manutenção</span></label>
      <label><input type="radio" name="experiencia" value="Ainda estou pesquisando"><span>Só pesquisando</span></label>
    </div>
  </fieldset>
  <div class="hp" aria-hidden="true"><input tabindex="-1" autocomplete="off" name="site"></div>
  <label class="consent"><input type="checkbox" name="consentimento"><span>Autorizo a Botocenter Fortaleza a entrar em contato pelo WhatsApp e telefone para agendar minha avaliação, conforme a <a href="{{P}}privacidade.html">Política de Privacidade</a>.</span></label>
  <p class="erro" role="alert"></p>
  <button type="submit" class="btn btn-primario">{IC['whats']} Continuar no WhatsApp</button>
</form>"""

def rodape(p):
    lista_u = "".join(f'<li><a href="{p}unidades/{u["slug"]}.html">{esc(u["nome"])}</a></li>' for u in UNIDADES)
    modal = form_campos("m").replace("{P}", p).replace('<form class="form form-agendar"', '<form class="form form-agendar" aria-labelledby="m-titulo"')
    modal = modal.replace("<h3", '<button type="button" class="fechar" aria-label="Fechar">×</button>\n  <h3', 1)
    return f"""
<footer class="rodape" id="contato">
  <div class="container grade">
    <div>
      <img class="logo-branco" src="{FOTOS['logo']}" alt="Botocenter" width="190" height="28">
      <p>Especialistas em toxina botulínica, preenchimento e bioestimulador. 8 unidades em Fortaleza e Eusébio.</p>
      <div class="redes">
        <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram @botocenterfortaleza">{IC['insta']}</a>
        <a href="{TIKTOK}" target="_blank" rel="noopener" aria-label="TikTok @botocenter.fortal">{IC['tiktok']}</a>
        <a href="#" data-whats aria-label="WhatsApp">{IC['whats'].replace('fill="currentColor"','fill="#fff"')}</a>
        <a href="mailto:{EMAIL}" aria-label="E-mail {EMAIL}">{IC['email']}</a>
      </div>
    </div>
    <div>
      <h4>Unidades</h4>
      <ul>{lista_u}</ul>
    </div>
    <div>
      <h4>Procedimentos</h4>
      <ul>
        <li><a href="{p}procedimentos/toxina-botulinica.html">Toxina botulínica</a></li>
        <li><a href="{p}procedimentos/preenchimento.html">Preenchimento</a></li>
        <li><a href="{p}procedimentos/bioestimulador.html">Bioestimulador de colágeno</a></li>
      </ul>
      <h4 style="margin-top:22px">Institucional</h4>
      <ul>
        <li><a href="{p}privacidade.html">Política de Privacidade</a></li>
        <li><a href="{RECLAME_AQUI}" target="_blank" rel="noopener">Reclame Aqui</a></li>
      </ul>
    </div>
    <div>
      <h4>Contato</h4>
      <ul>
        <li><a href="#" data-whats>WhatsApp (85) 99664-3522</a></li>
        <li><a href="tel:+558531817755">Telefone {WHATS_FIXO}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @botocenterfortaleza</a></li>
        <li><a href="{TIKTOK}" target="_blank" rel="noopener">TikTok @botocenter.fortal</a></li>
        <!-- PENDENTE: horário de atendimento da central no WhatsApp -->
      </ul>
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:16px"><a href="#agendar" class="btn btn-claro btn-sm" data-agendar>Agendar avaliação</a><a href="mailto:{EMAIL}" class="btn btn-claro-contorno btn-sm">{IC['email'].replace('<svg','<svg fill="currentColor"')} Enviar e-mail</a></div>
    </div>
  </div>
  <div class="container legal">
    <span>© <span data-ano>2026</span> Botocenter Fortaleza · Unidades franqueadas Botocenter.<!-- PENDENTE: razão social e CNPJ --></span>
    <span><!-- PENDENTE: responsável técnico (nome e registro no conselho) --></span>
  </div>
</footer>

<a class="whats-flutuante" href="#" data-whats="Olá! Vim pelo site e gostaria de agendar minha avaliação gratuita." aria-label="Conversar no WhatsApp">{IC['whats'].replace('fill="currentColor"','')}</a>
<div class="barra-celular"><a href="#agendar" class="btn btn-primario" data-agendar>Agendar avaliação gratuita</a></div>

<div class="modal" id="modal-agendar" role="dialog" aria-modal="true" aria-labelledby="m-titulo" aria-hidden="true">
  {modal}
</div>
<script src="{p}assets/js/main.js" defer></script>
</body>
</html>"""

def cartao_unidade(u, p, h="h3"):
    destaque = f'<div class="faixa-destaque">{"🏆 " if u["slug"]=="riomar-papicu" else ""}{esc(u["destaque"])}</div>' if u["destaque"] else ""
    cls = "cartao unidade destaque" if u["slug"] == "riomar-papicu" else "cartao unidade"
    return f"""<article class="{cls}" data-grupo="{u['grupo']}">
  {destaque}
  <div class="corpo">
    <div class="topo-cartao">
      <{h}><a href="{p}unidades/{u['slug']}.html">{esc(u['nome'])}</a></{h}>
      <span class="nota-g">{ESTRELA} {u['nota']} <small>({u['avals']})</small></span>
    </div>
    <p class="end">{esc(u['local'])}<br>{esc(u['rua'])} — {esc(u['bairro'])}, {esc(u['cidade'])}</p>
    <div class="horas"><b>Seg a sex:</b> {u['semana']} · <b>Sáb:</b> {u['sabado']} · <b>Dom:</b> {u['domingo']}</div>
    <div class="rodape-cartao">
      <a href="#agendar" class="btn btn-primario btn-sm" data-agendar data-unidade="{esc(u['nome'])}">Agendar aqui</a>
      <a href="{link_rota(u)}" class="btn btn-contorno btn-sm" target="_blank" rel="noopener">Como chegar</a>
      <a href="{p}unidades/{u['slug']}.html" class="link-seta">Ver unidade →</a>
    </div>
  </div>
</article>"""

def faq_html(itens):
    return "\n".join(f"<details><summary>{esc(q)}</summary><p>{r}</p></details>" for q, r in itens)

def faq_schema(itens):
    import re
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", r)}} for q, r in itens]}

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def negocio_schema(u):
    dias = {"Monday": u["semana"], "Tuesday": u["semana"], "Wednesday": u["semana"], "Thursday": u["semana"],
            "Friday": u["semana"], "Saturday": u["sabado"], "Sunday": u["domingo"]}
    horas = []
    for d, h in dias.items():
        if h == "Fechado":
            continue
        a, b = [x.strip().replace("h", ":00") for x in h.split("às")]
        a = a if len(a) == 5 else "0" + a
        horas.append({"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": a, "closes": b})
    return {"@context": "https://schema.org", "@type": "MedicalBusiness", "name": u["completo"],
            "url": f"{SITE_URL}unidades/{u['slug']}.html", "image": FOTOS["loja"], "telephone": "+55-85-99664-3522",
            "address": {"@type": "PostalAddress", "streetAddress": u["rua"] + " — " + u["local"], "addressLocality": u["cidade"],
                        "addressRegion": "CE", "postalCode": u["cep"], "addressCountry": "BR"},
            "aggregateRating": {"@type": "AggregateRating", "ratingValue": u["nota"].replace(",", "."), "reviewCount": u["avals"]},
            "openingHoursSpecification": horas, "parentOrganization": {"@type": "Organization", "name": "Botocenter"}}


# ---------- conteúdo ----------
FAQ_HOME = [
 ("A avaliação é mesmo gratuita?", "Sim. Na avaliação, um especialista conversa com você, analisa o seu rosto e indica o procedimento e as regiões mais adequadas. Não há compromisso de fazer o procedimento no mesmo dia."),
 ("Botox dói? Quanto tempo leva?", "A aplicação é feita com agulhas bem finas e costuma ser rápida. A maioria das pessoas sente apenas um leve desconforto. O especialista explica cada etapa antes de começar."),
 ("Em quanto tempo aparece o resultado e quanto ele dura?", "O efeito da toxina botulínica começa a aparecer nos primeiros dias e se completa ao longo das duas primeiras semanas. A duração varia de pessoa para pessoa; na avaliação você recebe a orientação de quando fazer a manutenção."),
 ("O que é o retorno de 15 dias?", "Depois da aplicação de toxina botulínica, você volta à unidade cerca de 15 dias depois para o especialista avaliar o resultado com você."),
 ("Quem não pode fazer?", "Gestantes, lactantes e pessoas com algumas condições de saúde não devem fazer os procedimentos. Por isso a avaliação vem antes: o especialista verifica se o procedimento é indicado para você."),
 ("Quem faz a aplicação?", "Profissionais habilitados e treinados no Protocolo Botocenter, com produtos de marcas reconhecidas no mercado."),
 ("Qual a diferença entre botox, preenchimento e bioestimulador?", "A toxina botulínica relaxa músculos e suaviza rugas de expressão, como testa e pés de galinha. O preenchimento com ácido hialurônico devolve volume e contorno, como em lábios e bigode chinês. O bioestimulador estimula o colágeno da própria pele, para mais firmeza."),
 ("Quais as formas de pagamento?", "Há condições de pagamento facilitadas. A equipe explica as opções na avaliação."),
 ("Preciso agendar?", "Recomendamos agendar para garantir o seu horário. É só preencher o formulário e continuar no WhatsApp."),
]

PROCS = {
 "toxina-botulinica": dict(
   titulo="Botox em Fortaleza", nome="Toxina botulínica (botox)", opcao="Toxina botulínica (botox)", foto=FOTOS["toxina"],
   meta="Botox em Fortaleza e Eusébio com o Protocolo Botocenter: até 4 regiões na mesma sessão, retorno em 15 dias e avaliação gratuita em 8 unidades.",
   lead="Suavize rugas e linhas de expressão com resultado natural. Avaliação gratuita e até 4 regiões na mesma sessão, com retorno em 15 dias.",
   selos=["Avaliação gratuita", "Até 4 regiões", "Retorno em 15 dias"],
   intro=["A toxina botulínica tipo A é aplicada em quantidades muito pequenas em músculos específicos do rosto. Ela faz esses músculos relaxarem, o que suaviza as linhas que se formam com as expressões.",
          "Na Botocenter, a aplicação segue o Protocolo Botocenter: o especialista define na avaliação as regiões e a quantidade certa para o seu rosto, respeitando o seu perfil e a sua naturalidade."],
   blocos_titulo="Regiões de aplicação",
   blocos=[("Testa", "Suaviza as linhas horizontais que aparecem ao levantar as sobrancelhas.", FOTOS["testa"]),
           ("Glabela", "Ameniza as linhas entre as sobrancelhas, aquelas da expressão de “bravo”.", FOTOS["glabela"]),
           ("Bunny lines", "Suaviza as linhas que se formam nas laterais do nariz ao sorrir.", FOTOS["bunny"]),
           ("Pés de galinha", "Ameniza as linhas no canto externo dos olhos.", FOTOS["pes"])],
   icones=True,
   passos=[("Avaliação gratuita", "O especialista analisa o seu rosto e as suas expressões."),
           ("Plano para você", "Vocês definem juntos as regiões e o que esperar do resultado."),
           ("Aplicação", "Rápida, com agulhas finas, na própria unidade."),
           ("Retorno em 15 dias", "Você volta para avaliar o resultado com o especialista.")],
   faq=[FAQ_HOME[1], FAQ_HOME[2], FAQ_HOME[3], FAQ_HOME[4],
        ("Posso fazer mais de uma região no mesmo dia?", "Sim. Pelo Protocolo Botocenter é possível tratar até 4 regiões na mesma sessão: testa, glabela, bunny lines e pés de galinha.")]),
 "preenchimento": dict(
   titulo="Preenchimento em Fortaleza", nome="Preenchimento com ácido hialurônico", opcao="Preenchimento", foto=FOTOS["preenchimento"],
   meta="Preenchimento com ácido hialurônico em Fortaleza e Eusébio: lábios, bigode chinês, malar, mento, marionete e mandíbula. Avaliação gratuita na Botocenter.",
   lead="Devolva volume e contorno ao rosto com ácido hialurônico, com naturalidade. Lábios, bigode chinês, malar, queixo, marionete e mandíbula.",
   selos=["Avaliação gratuita", "Duração de até 12 meses", "8 unidades"],
   intro=["O preenchimento usa ácido hialurônico, uma substância que já existe no nosso organismo, para repor volume, desenhar contornos e suavizar sulcos.",
          "Além de tratar rugas, ele permite fazer a harmonização do rosto. O especialista avalia as proporções do seu rosto e indica as regiões e a quantidade certas."],
   blocos_titulo="Regiões que podem ser tratadas",
   blocos=[("Preenchimento labial", "Mais volume, projeção e contorno para os lábios.", ""),
           ("Bigode chinês", "Suaviza o sulco que vai da lateral do nariz ao canto da boca.", ""),
           ("Malar", "Reestrutura o terço médio do rosto, na parte frontal da bochecha.", ""),
           ("Mento (queixo)", "Projeta, arredonda ou afina o queixo, sem cirurgia.", ""),
           ("Marionete", "Suaviza as linhas que descem do canto da boca até o queixo.", ""),
           ("Mandíbula", "Define o contorno do rosto, com harmonia e naturalidade.", "")],
   duracao="Duração de até 12 meses",
   icones=False,
   passos=[("Avaliação gratuita", "O especialista analisa as proporções do seu rosto."),
           ("Plano para você", "Definição das regiões e da quantidade de produto."),
           ("Aplicação", "Feita na unidade, com cuidado e técnica."),
           ("Acompanhamento", "Orientações de cuidados para os dias seguintes.")],
   faq=[("Quanto tempo dura o preenchimento?", "O efeito pode durar até 12 meses, variando conforme a região tratada e o organismo de cada pessoa."),
        ("Qual a diferença para o botox?", "O botox relaxa músculos e suaviza rugas de expressão. O preenchimento repõe volume e contorno, como em lábios, bigode chinês e queixo."),
        ("O resultado fica artificial?", "O objetivo é realçar a sua beleza com naturalidade. A quantidade e as regiões são definidas na avaliação, de acordo com o seu rosto."),
        FAQ_HOME[4]]),
 "bioestimulador": dict(
   titulo="Bioestimulador de colágeno em Fortaleza", nome="Bioestimulador de colágeno", opcao="Bioestimulador de colágeno", foto=FOTOS["bioestimulador"],
   meta="Bioestimulador de colágeno em Fortaleza e Eusébio: mais firmeza e menos flacidez, com efeito progressivo. Avaliação gratuita na Botocenter.",
   lead="Estimule o colágeno da sua própria pele para mais firmeza e sustentação, com resultado natural e progressivo.",
   selos=["Avaliação gratuita", "Efeito progressivo", "8 unidades"],
   intro=["Com o passar dos anos, a pele produz menos colágeno. Estima-se que essa produção caia cerca de 1% ao ano a partir dos 30 anos, o que favorece a flacidez e as rugas.",
          "O bioestimulador é injetado em camadas específicas da pele e estimula as células que produzem colágeno. Assim, a pele recupera aos poucos a firmeza perdida, de forma natural."],
   blocos_titulo="Onde pode ser aplicado",
   blocos=[("Bochechas", "Mais sustentação para o terço médio do rosto.", ""),
           ("Mandíbula e queixo", "Contorno mais definido e firme.", ""),
           ("Têmporas", "Repõe a estrutura da lateral do rosto.", ""),
           ("Pescoço", "Melhora a firmeza e a textura da pele.", "")],
   icones=False, foto_extra=FOTOS["colageno"],
   passos=[("Avaliação gratuita", "O especialista avalia o seu perfil e a qualidade da pele."),
           ("Protocolo personalizado", "Definição das regiões e do número de sessões."),
           ("Aplicação", "Com anestésico local, para mais conforto."),
           ("Resultado progressivo", "Os primeiros efeitos aparecem em algumas semanas.")],
   faq=[("Em quanto tempo vejo o resultado?", "Os efeitos podem ser percebidos de 4 a 6 semanas após a primeira sessão e continuam a evoluir, porque o organismo segue produzindo colágeno por até 24 meses."),
        ("Como fica a pele logo depois?", "É comum a pele ficar avermelhada e um pouco inchada, e podem surgir pequenos hematomas. O inchaço costuma regredir em algumas horas ou em até 3 dias."),
        ("A aplicação dói?", "O desconforto é mínimo, porque é usado anestésico local."),
        ("Quem não pode fazer?", "O procedimento não é indicado para pessoas com doenças do colágeno ou autoimunes, gestantes e lactantes. O especialista confirma na avaliação.")]),
}


# ---------- páginas ----------
def pagina_inicio():
    p = ""
    atalhos = "".join(f'<a href="#unidade-{u["slug"]}">{esc(u["nome"])}</a>' for u in UNIDADES)
    cartoes_u = "\n".join(cartao_unidade(u, p).replace("<article ", f'<article id="unidade-{u["slug"]}" ', 1) for u in UNIDADES)
    depo = "\n".join(f"""<figure class="depo"><div>{ESTRELA*5}</div><blockquote>“{esc(t)}”</blockquote><footer><b>{esc(n)}</b>{esc(un)} · Avaliação no Google</footer></figure>""" for t, n, un in DEPOIMENTOS)
    procs = [
        ("toxina-botulinica", "Toxina botulínica (botox)", "Suaviza rugas e linhas de expressão na testa, glabela, bunny lines e pés de galinha.", FOTOS["toxina"], True),
        ("preenchimento", "Preenchimento", "Volume e contorno para lábios, bigode chinês, malar, queixo, marionete e mandíbula.", FOTOS["preenchimento"], True),
        ("bioestimulador", "Bioestimulador de colágeno", "Estimula o colágeno da própria pele para mais firmeza e menos flacidez.", FOTOS["bioestimulador"], True),
        ("", "Skinbooster", "Hidratação profunda que devolve o viço natural da pele, de dentro para fora.", FOTOS["pexels_cachos"], False),
        ("", "Ultra Prime", "Tecnologia que estimula o colágeno para recuperar a firmeza do rosto sem cirurgia.", FOTOS["pexels_sorriso"], False),
    ]
    cps = []
    for slug, nome, txt, foto, pag in procs:
        opc = {"Toxina botulínica (botox)": "Toxina botulínica (botox)", "Preenchimento": "Preenchimento", "Bioestimulador de colágeno": "Bioestimulador de colágeno"}.get(nome, nome)
        mais = f'<a class="link-seta" href="procedimentos/{slug}.html">Saiba mais →</a>' if pag else ""
        cps.append(f"""<article class="cartao"><div class="foto" style="background-image:url('{foto}');{POS.get(foto,'')}" role="img" aria-label="{esc(nome)}"></div><div class="corpo"><h3>{esc(nome)}</h3><p>{esc(txt)}</p><div class="rodape-cartao"><a href="#agendar" class="btn btn-primario btn-sm" data-agendar data-procedimento="{esc(opc)}">Agendar</a>{mais}</div></div></article>""")
    regioes = "".join(f'<div class="regiao"><img src="{f}" alt="" loading="lazy" width="96" height="96"><b>{n}</b></div>' for n, f in [("Testa", FOTOS["testa"]), ("Glabela", FOTOS["glabela"]), ("Bunny lines", FOTOS["bunny"]), ("Pés de galinha", FOTOS["pes"])])
    insta_posts = INSTA_POSTS
    insta = "\n".join(f'<blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/{c}/" data-instgrm-version="14"><a href="https://www.instagram.com/reel/{c}/" target="_blank" rel="noopener">Ver no Instagram</a></blockquote>' for c in insta_posts)
    org = {"@context": "https://schema.org", "@type": "MedicalBusiness", "name": "Botocenter Fortaleza", "url": SITE_URL,
           "logo": FOTOS["logo"], "image": FOTOS["loja"], "telephone": "+55-85-99664-3522", "sameAs": [INSTAGRAM, TIKTOK], "email": EMAIL,
           "aggregateRating": {"@type": "AggregateRating", "ratingValue": f"{MEDIA:.1f}", "reviewCount": TOTAL_AVALS},
           "department": [{"@type": "MedicalBusiness", "name": u["completo"], "url": f"{SITE_URL}unidades/{u['slug']}.html"} for u in UNIDADES]}
    form = form_campos("f").replace("{P}", p)
    return head("Botocenter Fortaleza | Botox, preenchimento e bioestimulador — 8 unidades",
                "Botocenter em Fortaleza e Eusébio: toxina botulínica, preenchimento e bioestimulador de colágeno. 8 unidades, avaliação gratuita e agendamento pelo WhatsApp.",
                p, "", f'<link rel="preload" as="image" href="{FOTOS["hero"]}" fetchpriority="high">' + jsonld(org) + jsonld(faq_schema(FAQ_HOME))) + menu(p, True) + f"""
<main id="conteudo">
<section class="hero" aria-labelledby="titulo-hero">
  <div class="container hero-grid">
    <div class="hero-texto">
      <span class="pilula pilula-clara">Botocenter Fortaleza · 8 unidades</span>
      <h1 id="titulo-hero" style="margin-top:16px">Todo mundo faz botox <strong>na Botocenter</strong></h1>
      <p class="sub">Toxina botulínica, preenchimento e bioestimulador com o Protocolo Botocenter. Agende sua avaliação gratuita na unidade mais perto de você.</p>
      <div class="acoes">
        <a href="#agendar" class="btn btn-claro" data-agendar>Agendar avaliação gratuita</a>
        <a href="#unidades" class="btn btn-claro-contorno">Ver unidades</a>
      </div>
      <div class="nota">
        <span class="pilula pilula-clara">{ESTRELA} {media_txt()} no Google · mais de {TA_RED} avaliações</span>
        <span class="pilula pilula-clara">Retorno em 15 dias</span>
      </div>
    </div>
    <div class="hero-foto"><img class="hero-circ" src="{FOTOS['hero']}" alt="Mulher com pele natural e cuidada" width="600" height="600" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<div class="container atalhos"><div class="caixa"><strong>Unidades:</strong>{atalhos}</div></div>

<section class="numeros" aria-label="Botocenter em números" style="margin-top:70px">
  <div class="container grade">
    <div><b>8</b><span>unidades em Fortaleza e Eusébio</span></div>
    <div><b>+100</b><span>unidades pelo Brasil</span></div>
    <div><b>+135 mil</b><span>aplicações de botox por ano na rede</span></div>
    <div><b>{media_txt()}</b><span>de nota no Google, com {TA} avaliações</span></div>
  </div>
</section>

<section id="procedimentos" aria-labelledby="t-proc">
  <div class="container">
    <div class="cabeca"><span class="sobretitulo">Procedimentos</span><h2 id="t-proc">Escolha o cuidado <strong>que combina com você</strong></h2><p>Todos os procedimentos estão disponíveis nas 8 unidades. Na avaliação gratuita, o especialista indica o mais adequado para o seu rosto.</p></div>
    <div class="grade-procs">{''.join(cps)}</div>
    <div style="margin-top:56px" class="cabeca"><span class="sobretitulo">Toxina botulínica</span><h2>Até 4 regiões <strong>na mesma sessão</strong></h2></div>
    <div class="regioes">{regioes}</div>
  </div>
</section>

<section id="como-funciona" class="fundo-cinza" aria-labelledby="t-prot">
  <div class="container protocolo">
    <div class="foto-loja" style="background-image:url('{FOTOS['loja']}')" role="img" aria-label="Recepção de uma unidade Botocenter"></div>
    <div>
      <span class="sobretitulo">Como funciona</span>
      <div class="cabeca" style="margin-bottom:0"><h2 id="t-prot">Protocolo <strong>Botocenter</strong></h2>
      <p>Um protocolo exclusivo de aplicação, montado na avaliação de cada paciente. Assim, a área e a quantidade de produto são as mais adequadas para você, com segurança e resultado natural.</p></div>
      <ol class="passos">
        <li><span><b>Faça sua avaliação gratuita</b>com um dos nossos especialistas.</span></li>
        <li><span><b>Receba um plano feito para você</b>com as regiões e o procedimento indicados.</span></li>
        <li><span><b>Faça a aplicação e volte em 15 dias</b>para o especialista acompanhar o seu resultado.</span></li>
      </ol>
      <a href="#agendar" class="btn btn-primario" style="margin-top:24px" data-agendar>Quero minha avaliação</a>
    </div>
  </div>
</section>

<section id="unidades" aria-labelledby="t-uni">
  <div class="container">
    <div class="cabeca"><span class="sobretitulo">Unidades</span><h2 id="t-uni">Encontre a Botocenter <strong>mais perto de você</strong></h2></div>
    <div class="filtro" role="group" aria-label="Filtrar unidades">
      <button data-filtro="todas" aria-pressed="true">Todas</button>
      <button data-filtro="shopping" aria-pressed="false">Em shopping</button>
      <button data-filtro="rua" aria-pressed="false">Fora de shopping</button>
      <button data-filtro="aberto-domingo" aria-pressed="false">Abertas no domingo</button>
      <button data-filtro="eusebio" aria-pressed="false">Eusébio</button>
    </div>
    <div class="grade-cartoes">{cartoes_u}</div>
    <p class="aviso">Horários conforme o Google Maps. Em feriados, confirme pelo WhatsApp.</p>
  </div>
</section>

<section class="fundo-cinza" aria-labelledby="t-depo">
  <div class="container">
    <div class="cabeca"><span class="sobretitulo">Avaliações</span><h2 id="t-depo">Quem faz, <strong>recomenda</strong></h2><p>{ESTRELA} {media_txt()} de média no Google, com {TA} avaliações nas 8 unidades.</p></div>
    <div class="marquee" aria-label="Depoimentos do Google"><div class="marquee-trilho">{depo}<div class="marquee-copia" aria-hidden="true">{depo}</div></div></div>
  </div>
</section>

<section aria-labelledby="t-rep">
  <div class="container">
    <div class="cabeca centro"><span class="sobretitulo">Confiança</span><h2 id="t-rep">Uma rede <strong>que você pode checar</strong></h2></div>
    <div class="reputacao">
      <a class="rep" href="https://www.google.com/maps/search/botocenter+fortaleza" target="_blank" rel="noopener"><b>{ESTRELA} {media_txt()}</b><span>no Google, com {TA} avaliações</span><span class="link-seta">Ver avaliações →</span></a>
      <a class="rep" href="{RECLAME_AQUI}" target="_blank" rel="noopener"><span class="ra">Reclame<i>AQUI</i></span><span>Confira a reputação da Botocenter no Reclame Aqui</span><span class="link-seta">Ver perfil →</span></a>
      <div class="rep"><b>+100</b><span>unidades Botocenter pelo Brasil, com o mesmo protocolo</span></div>
    </div>
  </div>
</section>

<section class="fundo-cinza" aria-labelledby="t-insta">
  <div class="container">
    <div class="cabeca"><span class="sobretitulo">@botocenterfortaleza</span><h2 id="t-insta">Acompanhe <strong>no Instagram</strong></h2><p>Dicas, bastidores e explicações dos nossos especialistas.</p></div>
    <!-- Para atualizar sozinho com as novas postagens: troque este bloco pelo código de um widget de feed (ex.: Behold, LightWidget ou Elfsight) conectado ao @botocenterfortaleza -->
    <div class="insta">{insta}</div>
    <p style="margin-top:24px"><a class="btn btn-contorno" href="{INSTAGRAM}" target="_blank" rel="noopener">Seguir @botocenterfortaleza</a></p>
  </div>
</section>

<section id="duvidas" aria-labelledby="t-faq">
  <div class="container">
    <div class="cabeca centro"><span class="sobretitulo">Dúvidas frequentes</span><h2 id="t-faq">Tudo o que você precisa saber <strong>antes da avaliação</strong></h2></div>
    <!-- Textos de saúde: revisar com o responsável técnico antes de publicar -->
    <div class="faq">{faq_html(FAQ_HOME)}</div>
  </div>
</section>

<section class="agendar" id="agendar" aria-labelledby="f-titulo">
  <div class="container grade">
    <div>
      <span class="sobretitulo" style="color:#9fe0d8">Avaliação gratuita</span>
      <h2>Agende sua <strong>avaliação gratuita</strong></h2>
      <p style="margin-top:14px;color:rgba(255,255,255,.9)">Deixe seu nome e telefone e continue a conversa no WhatsApp. Nossa central confirma a unidade, a data e o horário.</p>
      <div class="foto-circ" style="background-image:url('{FOTOS['pexels_agendar']}')" role="img" aria-label="Mulher sorrindo com a mão no rosto"></div>
    </div>
    {form}
  </div>
</section>
</main>
""" + rodape(p)


def pagina_proc(slug, d):
    p = "../"
    blocos = []
    for n, t, ic in d["blocos"]:
        topo = f'<img src="{ic}" alt="" loading="lazy" width="96" height="96" style="width:96px;margin:22px 0 0 22px;border-radius:50%;box-shadow:var(--sombra)">' if ic else ""
        dur = f'<span class="dur">{d["duracao"]}</span>' if d.get("duracao") else ""
        blocos.append(f'<article class="cartao">{topo}<div class="corpo"><h3>{n}</h3><p>{t}</p>{dur}<div class="rodape-cartao"><a href="#agendar" class="btn btn-contorno btn-sm" data-agendar data-procedimento="{esc(d["opcao"])}">Agendar avaliação</a></div></div></article>')
    passos = "".join(f"<li><span><b>{a}</b>{b}</span></li>" for a, b in d["passos"])
    intro = "".join(f"<p>{x}</p>" for x in d["intro"])
    extra = f'<img src="{d["foto_extra"]}" alt="Ilustração da perda de colágeno ao longo dos anos" loading="lazy" style="margin-top:28px;border-radius:var(--raio);box-shadow:var(--sombra);max-width:620px;width:100%">' if d.get("foto_extra") else ""
    unis = "\n".join(cartao_unidade(u, p).replace(f'data-unidade="{esc(u["nome"])}"', f'data-unidade="{esc(u["nome"])}" data-procedimento="{esc(d["opcao"])}"') for u in UNIDADES)
    selos = "".join(f'<span class="pilula pilula-clara">{s}</span>' for s in d["selos"])
    outros = "".join(f'<a class="btn btn-contorno btn-sm" href="{s}.html">{PROCS[s]["nome"]}</a> ' for s in PROCS if s != slug)
    return head(f"{d['titulo']} | Botocenter Fortaleza", d["meta"], p, f"procedimentos/{slug}.html", jsonld(faq_schema(d["faq"]))) + menu(p) + f"""
<main id="conteudo">
<section class="faixa-topo">
  <div class="container grade">
    <div>
      <div class="migalhas"><a href="../index.html">Início</a> · <a href="../index.html#procedimentos">Procedimentos</a></div>
      <h1>{d['titulo']}</h1>
      <p>{d['lead']}</p>
      <a href="#agendar" class="btn btn-claro" data-agendar data-procedimento="{esc(d['opcao'])}">Agendar avaliação gratuita</a>
      <div class="selos">{selos}</div>
    </div>
    <div class="foto-topo" style="background-image:url('{d['foto']}');{POS.get(d['foto'],'')}" role="img" aria-label="{esc(d['nome'])}"></div>
  </div>
</section>

<section aria-labelledby="t-oque">
  <div class="container bloco-texto">
    <span class="sobretitulo">O que é</span>
    <h2 id="t-oque" style="font-size:1.8rem;margin-bottom:14px">{d['nome']}</h2>
    {intro}
    {extra}
    <!-- PENDENTE (lembrete do Paulo): marcas dos produtos usados em Fortaleza — em aberto -->
  </div>
</section>

<section class="fundo-cinza" aria-labelledby="t-reg">
  <div class="container">
    <div class="cabeca"><h2 id="t-reg">{d['blocos_titulo']}</h2></div>
    <div class="regioes-lista">{''.join(blocos)}</div>
  </div>
</section>

<section aria-labelledby="t-como">
  <div class="container" style="max-width:820px">
    <div class="cabeca"><span class="sobretitulo">Passo a passo</span><h2 id="t-como">Como é <strong>o atendimento</strong></h2></div>
    <ol class="passos">{passos}</ol>
  </div>
</section>

<section class="fundo-cinza" aria-labelledby="t-onde">
  <div class="container">
    <div class="cabeca"><span class="sobretitulo">Onde fazer</span><h2 id="t-onde">Disponível <strong>nas 8 unidades</strong></h2></div>
    <div class="grade-cartoes">{unis}</div>
  </div>
</section>

<section aria-labelledby="t-faq">
  <div class="container">
    <div class="cabeca centro"><h2 id="t-faq">Perguntas <strong>frequentes</strong></h2></div>
    <!-- Textos de saúde: revisar com o responsável técnico antes de publicar -->
    <div class="faq">{faq_html(d['faq'])}</div>
    <p style="text-align:center;margin-top:30px">Conheça também: {outros}</p>
  </div>
</section>
{secao_agendar(p, d['opcao'])}
</main>
""" + rodape(p)


def secao_agendar(p, proc="", uni=""):
    f = form_campos("f").replace("{P}", p)
    if proc:
        f = f.replace(f'<option value="{esc(proc)}">', f'<option value="{esc(proc)}" selected>')
    if uni:
        f = f.replace(f'<option value="{esc(uni)}">', f'<option value="{esc(uni)}" selected>')
    return f"""<section class="agendar" id="agendar" aria-labelledby="f-titulo">
  <div class="container grade">
    <div><h2>Agende sua <strong>avaliação gratuita</strong></h2><p style="margin-top:14px;color:rgba(255,255,255,.9)">Preencha e continue no WhatsApp. Nossa central confirma a data e o horário.</p></div>
    {f}
  </div>
</section>"""


def pagina_unidade(u):
    p = "../"
    procs = "".join(f"""<article class="cartao"><div class="foto" style="background-image:url('{d['foto']}');{POS.get(d['foto'],'')}" role="img" aria-label="{esc(d['nome'])}"></div><div class="corpo"><h3>{d['nome']}</h3><p>{d['lead']}</p><div class="rodape-cartao"><a href="#agendar" class="btn btn-primario btn-sm" data-agendar data-unidade="{esc(u['nome'])}" data-procedimento="{esc(d['opcao'])}">Agendar</a><a class="link-seta" href="../procedimentos/{s}.html">Saiba mais →</a></div></div></article>""" for s, d in PROCS.items())
    deps = [x for x in DEPOIMENTOS if x[2].endswith(u["nome"])]
    depo_html = ""
    if deps:
        depo_html = f"""<section aria-labelledby="t-dep"><div class="container"><div class="cabeca"><h2 id="t-dep">O que dizem <strong>sobre esta unidade</strong></h2></div><div class="carrossel">""" + "".join(
            f'<figure class="depo"><div>{ESTRELA*5}</div><blockquote>“{esc(t)}”</blockquote><footer><b>{esc(n)}</b>Avaliação no Google</footer></figure>' for t, n, _ in deps) + "</div></div></section>"
    outras = "".join(f'<a class="btn btn-contorno btn-sm" href="{o["slug"]}.html">{esc(o["nome"])}</a> ' for o in UNIDADES if o is not u)
    destaque = f'<span class="selo-destaque" style="margin-bottom:12px">{esc(u["destaque"])}</span>' if u["destaque"] else ""
    domingo = '<span class="pilula pilula-clara">Aberta aos domingos</span>' if u["domingo"] != "Fechado" else ""
    emb = "https://www.google.com/maps?q=" + quote(maps_q(u)) + "&output=embed"
    titulo = f"{u['completo']} | Botox em {u['bairro']}, {u['cidade']}"
    return head(titulo, f"{u['completo']}: {u['rua']}, {u['bairro']}, {u['cidade']}. Toxina botulínica, preenchimento e bioestimulador. Nota {u['nota']} no Google. Agende sua avaliação gratuita.",
                p, f"unidades/{u['slug']}.html", jsonld(negocio_schema(u))) + menu(p) + f"""
<main id="conteudo">
<section class="faixa-topo">
  <div class="container grade">
    <div>
      <div class="migalhas"><a href="../index.html">Início</a> · <a href="../index.html#unidades">Unidades</a></div>
      {destaque}
      <h1>{esc(u['completo'])}</h1>
      <p>{esc(u['local'])} · {esc(u['rua'])} — {esc(u['bairro'])}, {esc(u['cidade'])}. Toxina botulínica, preenchimento, bioestimulador e mais, com avaliação gratuita.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <a href="#agendar" class="btn btn-claro" data-agendar data-unidade="{esc(u['nome'])}">Agendar nesta unidade</a>
        <a href="{link_rota(u)}" class="btn btn-claro-contorno" target="_blank" rel="noopener">Como chegar</a>
      </div>
      <div class="selos"><span class="pilula pilula-clara">{ESTRELA} {u['nota']} no Google ({u['avals']} avaliações)</span>{domingo}</div>
    </div>
    <div class="foto-topo" style="background-image:url('{FOTOS['loja_modelo']}');background-position:center 25%" role="img" aria-label="Cliente em frente a uma unidade Botocenter"></div>
  </div>
</section>

<section aria-labelledby="t-info">
  <div class="container info-unidade">
    <div>
      <span class="sobretitulo">Endereço e horário</span>
      <h2 id="t-info" style="font-size:1.6rem;margin-bottom:12px">{esc(u['nome'])}</h2>
      <p>{IC['pin']} {esc(u['local'])}<br>{esc(u['rua'])} — {esc(u['bairro'])}, {esc(u['cidade'])} - CE, {u['cep']}</p>
      <table class="tabela-horas" style="margin-top:18px"><caption class="sr-only">Horário de funcionamento</caption>
        <tr><td>Segunda a sexta</td><td>{u['semana']}</td></tr>
        <tr><td>Sábado</td><td>{u['sabado']}</td></tr>
        <tr><td>Domingo</td><td>{u['domingo']}</td></tr>
      </table>
      <p class="aviso">Horários conforme o Google Maps. Em feriados, confirme pelo WhatsApp.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:20px">
        <a href="{link_rota(u)}" class="btn btn-contorno btn-sm" target="_blank" rel="noopener">Google Maps</a>
        <a href="{link_waze(u)}" class="btn btn-contorno btn-sm" target="_blank" rel="noopener">Waze</a>
        <a href="#" class="btn btn-whats btn-sm" data-whats="Olá! Vim pelo site e tenho uma dúvida sobre a unidade {esc(u['nome'])}.">{IC['whats']} Tirar dúvida</a>
      </div>
    </div>
    <div class="mapa"><iframe src="{emb}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa da unidade {esc(u['nome'])}"></iframe></div>
  </div>
</section>

<section class="fundo-cinza" aria-labelledby="t-procs">
  <div class="container">
    <div class="cabeca"><span class="sobretitulo">Procedimentos</span><h2 id="t-procs">O que você encontra <strong>nesta unidade</strong></h2></div>
    <div class="grade-cartoes">{procs}</div>
    <!-- Fase 2: profissionais desta unidade (nome, foto, registro, especialidade) -->
  </div>
</section>
{depo_html}
<section aria-label="Outras unidades"><div class="container"><div class="cabeca"><h2>Outras <strong>unidades</strong></h2></div><p>{outras}</p></div></section>
{secao_agendar(p, uni=u['nome'])}
</main>
""" + rodape(p)


def pagina_privacidade():
    p = ""
    return head("Política de Privacidade | Botocenter Fortaleza", "Como a Botocenter Fortaleza trata os dados pessoais enviados pelo site.", p, "privacidade.html") + menu(p) + """
<main id="conteudo">
<section class="faixa-topo" style="padding-bottom:50px"><div class="container"><div class="migalhas"><a href="index.html">Início</a></div><h1>Política de Privacidade</h1><p>Última atualização: dezembro de 2026.</p></div></section>
<section><div class="container texto-legal">
<!-- PENDENTE: revisar com o jurídico e preencher razão social, CNPJ e e-mail de contato -->
<p>Esta política explica como as unidades Botocenter de Fortaleza e Eusébio (“Botocenter Fortaleza”) tratam os dados pessoais enviados por este site, de acordo com a Lei Geral de Proteção de Dados (Lei nº 13.709/2018).</p>
<h2>Quem é o responsável pelos dados</h2>
<p>[Razão social e CNPJ a definir], unidade franqueada da rede Botocenter. Contato sobre privacidade: [e-mail a definir].</p>
<h2>Quais dados coletamos</h2>
<ul><li>No formulário de agendamento: nome, telefone/WhatsApp, unidade de preferência, procedimento de interesse e se você já fez procedimento injetável.</li>
<li>Dados de navegação, como páginas visitadas e cliques, por meio de ferramentas de análise (Google Analytics e Meta Pixel), quando ativadas.</li></ul>
<h2>Para que usamos</h2>
<ul><li>Entrar em contato para agendar a sua avaliação e responder às suas dúvidas.</li>
<li>Entender como o site é usado, para melhorá-lo.</li></ul>
<p>Não vendemos nem compartilhamos seus dados com terceiros para fins de marketing.</p>
<h2>Base legal e prazo</h2>
<p>Usamos os dados com base no seu consentimento, dado ao marcar a autorização no formulário. Os dados de contato ficam guardados enquanto forem necessários para o atendimento ou até você pedir a exclusão.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir a qualquer momento acesso, correção ou exclusão dos seus dados, ou retirar o consentimento, pelo e-mail acima ou pelo WhatsApp da central.</p>
<h2>Conversas pelo WhatsApp</h2>
<p>Ao continuar no WhatsApp, a conversa também segue os termos e a política de privacidade do WhatsApp.</p>
</div></section>
</main>
""" + rodape(p)


def escrever(caminho, conteudo):
    prof = caminho.count("/")
    conteudo = conteudo.replace("__RAIZ__/", "../" * prof)
    c = os.path.join(RAIZ, caminho)
    os.makedirs(os.path.dirname(c), exist_ok=True)
    with open(c, "w", encoding="utf-8") as f:
        f.write(conteudo)

escrever("index.html", pagina_inicio())
escrever("privacidade.html", pagina_privacidade())
for s, d in PROCS.items():
    escrever(f"procedimentos/{s}.html", pagina_proc(s, d))
for u in UNIDADES:
    escrever(f"unidades/{u['slug']}.html", pagina_unidade(u))

# sitemap e robots
urls = ["", "privacidade.html"] + [f"procedimentos/{s}.html" for s in PROCS] + [f"unidades/{u['slug']}.html" for u in UNIDADES]
escrever("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE_URL}{x}</loc></url>\n" for x in urls) + "</urlset>\n")
escrever("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
print("ok", len(urls), "páginas", TOTAL_AVALS, round(MEDIA, 3))
