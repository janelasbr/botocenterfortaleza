# Dados do site Botocenter Fortaleza (fonte: PRD, Google Maps e site oficial, 18/12/2026)

IMG = "https://www.botocenter.com.br/wp-content/uploads/"

FOTOS = {
    "logo": IMG + "2021/11/logo-botocenter.svg",
    "hero": "__RAIZ__/assets/img/capa-modelo.webp",  # 600x600, ~19 KB (feita a partir da foto do site oficial)
    "loja": IMG + "2022/08/5.jpg",
    "sorriso": IMG + "2025/01/procendimentos-exclusivos.webp",
    "toxina": "__RAIZ__/assets/img/botox-modelo-hd.jpg",  # foto da campanha Botocenter (Instagram @botocenterfortaleza), alta resolução, sem selo e sem logo
    "preenchimento": IMG + "2024/04/mento-desktop.webp",
    "bioestimulador": IMG + "2022/08/Sem-Titulo-2_otimizada.webp",
    "loja_modelo": "__RAIZ__/assets/img/loja-modelo.jpg",  # arte da Botocenter na frente da loja, sem textos
    "mandibula": IMG + "2024/04/mandibula-desktop.webp",
    "perfil": IMG + "2022/08/Sem-Titulo-3_otimizada.webp",
    # Bancos gratuitos (Pexels, licença livre para uso comercial)
    "pexels_cachos": "https://images.pexels.com/photos/6706850/pexels-photo-6706850.jpeg?auto=compress&cs=tinysrgb&w=1200",
    "pexels_sorriso": "https://images.pexels.com/photos/34287899/pexels-photo-34287899/free-photo-of-cheerful-woman-posing-in-casual-attire.jpeg?auto=compress&cs=tinysrgb&w=1200",
    "pexels_agendar": "https://images.pexels.com/photos/4926674/pexels-photo-4926674.jpeg?auto=compress&cs=tinysrgb&w=800",
    "colageno": IMG + "2022/08/BIOESTIMULADOR-LP_0003_perda-de-colageno_otimizada.webp",
    "testa": IMG + "2021/08/pontos-testa@2x.png",
    "glabela": IMG + "2021/08/pontos-glabela@2x.png",
    "bunny": IMG + "2022/03/bl.png",
    "pes": IMG + "2021/08/pontos-pes-de-galinha@2x.png",
}

WHATS_FIXO = "(85) 3181-7755"
INSTAGRAM = "https://www.instagram.com/botocenterfortaleza/"
TIKTOK = "https://www.tiktok.com/@botocenter.fortal"
EMAIL = "contato@botocenterfortaleza.com.br"
# Posts do Instagram incorporados no início. Testados em 18/12/2026: todos permitem incorporação.
# Para testar um novo: abrir https://www.instagram.com/reel/CODIGO/embed/ — se aparecer "link quebrado", não use.
INSTA_POSTS = ["DQcCx17kYfE", "DXHT2XNkTdE", "DOqqOlxjmSg"]
RECLAME_AQUI = "https://www.reclameaqui.com.br/empresa/botocenter/"
SITE_URL = "https://www.botocenterfortaleza.com.br/"  # domínio a definir

UNIDADES = [
    dict(slug="riomar-papicu", nome="RioMar Papicu", completo="Botocenter Shopping RioMar Papicu",
         local="Shopping RioMar Fortaleza · Piso E2, Loja 235", rua="R. Des. Lauro Nogueira, 1500",
         bairro="Papicu", cidade="Fortaleza", cep="60175-055", grupo="shopping fortaleza aberto-domingo",
         semana="10h às 22h", sabado="10h às 22h", domingo="13h às 21h", nota="4,7", avals=468,
         destaque="Melhor franquia Botocenter do Brasil"),
    dict(slug="riomar-kennedy", nome="RioMar Kennedy", completo="Botocenter Shopping RioMar Kennedy",
         local="Shopping RioMar Kennedy", rua="Av. Sgt. Hermínio Sampaio, 3100",
         bairro="Presidente Kennedy", cidade="Fortaleza", cep="60355-512", grupo="shopping fortaleza aberto-domingo",
         semana="10h às 22h", sabado="10h às 22h", domingo="14h às 20h", nota="4,8", avals=40, destaque=""),
    dict(slug="parangaba", nome="Parangaba", completo="Botocenter Shopping Parangaba",
         local="Shopping Parangaba", rua="Rua Germano Franck, 300",
         bairro="Parangaba", cidade="Fortaleza", cep="60740-020", grupo="shopping fortaleza aberto-domingo",
         semana="10h às 21h", sabado="10h às 21h", domingo="14h às 20h", nota="4,6", avals=182, destaque=""),
    dict(slug="benfica", nome="Benfica", completo="Botocenter Shopping Benfica",
         local="Shopping Benfica", rua="Av. Carapinima, 2200",
         bairro="Benfica", cidade="Fortaleza", cep="60040-531", grupo="shopping fortaleza aberto-domingo",
         semana="10h às 21h", sabado="10h às 21h", domingo="14h às 20h", nota="4,8", avals=100, destaque=""),
    dict(slug="terrazo", nome="Terrazo", completo="Botocenter Terrazo Shopping",
         local="Terrazo Shopping · Piso 02, Loja 223", rua="Av. dos Jardins, 864",
         bairro="Coaçu", cidade="Eusébio", cep="61760-000", grupo="shopping eusebio aberto-domingo",
         semana="10h às 22h", sabado="10h às 22h", domingo="14h às 20h", nota="4,8", avals=102, destaque=""),
    dict(slug="red-mall", nome="Red Mall", completo="Botocenter Red Mall",
         local="Red Mall · Loja 5", rua="Av. Dr. Silas Munguba, 643",
         bairro="Parangaba", cidade="Fortaleza", cep="60740-005", grupo="shopping fortaleza",
         semana="10h às 17h", sabado="10h às 17h", domingo="Fechado", nota="5,0", avals=37, destaque=""),
    dict(slug="plaza-tower", nome="Plaza Tower", completo="Botocenter Plaza Tower",
         local="Edifício Plaza Tower · Sala 18", rua="Rua Santos Dumont, 2626",
         bairro="Aldeota", cidade="Fortaleza", cep="60150-162", grupo="rua fortaleza",
         semana="9h às 17h", sabado="9h às 12h", domingo="Fechado", nota="4,9", avals=108, destaque=""),
    dict(slug="montese", nome="Montese", completo="Botocenter Montese",
         local="Complexo Boto+", rua="Av. Professor Gomes de Matos, 1467",
         bairro="Montese", cidade="Fortaleza", cep="60420-431", grupo="rua fortaleza",
         semana="9h às 17h", sabado="Fechado", domingo="Fechado", nota="5,0", avals=55, destaque="Complexo Boto+"),
]

TOTAL_AVALS = sum(u["avals"] for u in UNIDADES)
MEDIA = sum(float(u["nota"].replace(",", ".")) * u["avals"] for u in UNIDADES) / TOTAL_AVALS

PROC_OPCOES = ["Toxina botulínica (botox)", "Preenchimento", "Bioestimulador de colágeno", "Skinbooster", "Ultra Prime", "Ainda não sei"]

# Depoimentos reais do Google Maps (trechos exibidos em 18/12/2026)
DEPOIMENTOS = [
    ("Os profissionais são muito atenciosos, esclarecendo todas as dúvidas.", "Cliente", "RioMar Papicu"),
    ("Gostei muito do atendimento da Amanda Almeida! Ela foi muito simpática, atenciosa e prestativa durante todo o agendamento.", "Kaiane P.", "RioMar Papicu"),
    ("A atendente e a doutora Daniele são muito humanas e acolhedoras.", "Cliente", "Red Mall"),
    ("Excelente atendimento, local organizado.", "Cliente", "Montese"),
    ("Fui super bem atendida pela Evelin da recepção.", "Cliente", "Shopping Benfica"),
    ("Boa recepção e atendimento ótimo com a recepcionista Duda.", "Cliente", "RioMar Papicu"),
]
