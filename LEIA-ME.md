# Site Botocenter Fortaleza — como usar

Abra `index.html` no navegador. Para publicar, envie a pasta inteira para a hospedagem (ex.: Netlify, Vercel, Cloudflare Pages ou a hospedagem do domínio).

## Onde mudar as coisas
- **Número do WhatsApp:** `assets/js/main.js`, linha `var WHATSAPP = "5585996643522";` (provisório). Trocar também o número exibido no rodapé, em `build/gerar.py`.
- **Gravar os contatos numa planilha:** `assets/js/main.js`, `LEAD_ENDPOINT` (URL de um Google Apps Script). Vazio = só abre o WhatsApp.
- **Unidades, horários, notas, depoimentos:** `build/dados.py`. Depois rode `python3 build/gerar.py` para gerar as páginas de novo.
- **Textos dos procedimentos e perguntas frequentes:** `build/gerar.py` (FAQ_HOME e PROCS).
- **Cores e visual:** `assets/css/style.css` (variáveis no topo).
- **Domínio:** `SITE_URL` em `build/dados.py` (usado em sitemap, links canônicos e dados para o Google).

## Páginas
- Início (`index.html`), Política de Privacidade
- 3 procedimentos: toxina botulínica, preenchimento, bioestimulador
- 8 unidades: RioMar Papicu, RioMar Kennedy, Parangaba, Benfica, Terrazo, Red Mall, Plaza Tower, Montese

## Pendências marcadas no código (procure por "PENDENTE")
- **LEMBRETE:** marcas dos produtos usados em Fortaleza (em aberto)
- Razão social, CNPJ e responsável técnico (rodapé e Política de Privacidade)
- Horário de atendimento da central no WhatsApp
- Revisão dos textos de saúde pelo responsável técnico
- Fase 2: profissionais com registro em cada unidade
- Google Analytics e Meta Pixel

## Instagram no início
- Os 3 posts são fixos: **não** atualizam sozinhos. Para trocar, edite `INSTA_POSTS` em `build/dados.py` e rode `python3 build/gerar.py`.
- Antes de usar um post, abra `https://www.instagram.com/reel/CODIGO/embed/`. Se aparecer "link quebrado", o Instagram não permite incorporar esse post (comum em posts em parceria ou com música protegida).
- Para o feed atualizar sozinho com as novas postagens, use um widget de feed (ex.: Behold, LightWidget ou Elfsight) conectado ao @botocenterfortaleza e cole o código dele no lugar do bloco marcado no `index.html`.
