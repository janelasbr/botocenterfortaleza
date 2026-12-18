/* Botocenter Fortaleza — scripts do site */
(function () {
  "use strict";

  // ===== CONFIGURAÇÃO =====
  // Número do WhatsApp central (só dígitos, com 55 + DDD). Provisório.
  var WHATSAPP = "5585996643522";
  // Endereço para gravar os contatos antes de abrir o WhatsApp
  // (ex.: URL de um Google Apps Script ligado a uma planilha). Vazio = não grava.
  var LEAD_ENDPOINT = "";
  // =========================

  // Menu do celular
  var hamb = document.querySelector(".hamb");
  var nav = document.querySelector(".menu nav");
  if (hamb && nav) {
    hamb.addEventListener("click", function () {
      var aberto = nav.classList.toggle("aberto");
      hamb.setAttribute("aria-expanded", aberto ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { nav.classList.remove("aberto"); hamb.setAttribute("aria-expanded", "false"); });
    });
  }

  // Ano no rodapé
  document.querySelectorAll("[data-ano]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Filtro de unidades
  var filtros = document.querySelectorAll(".filtro button");
  filtros.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filtro");
      filtros.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      document.querySelectorAll(".unidade[data-grupo]").forEach(function (c) {
        c.hidden = !(f === "todas" || c.getAttribute("data-grupo").indexOf(f) > -1);
      });
    });
  });

  // Modal de agendamento
  var modal = document.getElementById("modal-agendar");
  var ultimoFoco = null;
  function abrirModal(unidade, procedimento) {
    if (!modal) return;
    ultimoFoco = document.activeElement;
    var form = modal.querySelector("form");
    if (unidade) form.querySelector("[name=unidade]").value = unidade;
    if (procedimento) form.querySelector("[name=procedimento]").value = procedimento;
    modal.classList.add("aberto");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    setTimeout(function () { form.querySelector("[name=nome]").focus(); }, 50);
  }
  function fecharModal() {
    if (!modal) return;
    modal.classList.remove("aberto");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    if (ultimoFoco) ultimoFoco.focus();
  }
  document.querySelectorAll("[data-agendar]").forEach(function (el) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      abrirModal(el.getAttribute("data-unidade"), el.getAttribute("data-procedimento"));
    });
  });
  if (modal) {
    modal.addEventListener("click", function (e) { if (e.target === modal) fecharModal(); });
    modal.querySelector(".fechar").addEventListener("click", fecharModal);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && modal.classList.contains("aberto")) fecharModal(); });
  }

  // Máscara de telefone (85) 9XXXX-XXXX
  document.querySelectorAll("input[name=telefone]").forEach(function (inp) {
    inp.addEventListener("input", function () {
      var d = inp.value.replace(/\D/g, "").slice(0, 11);
      var r = d;
      if (d.length > 2) r = "(" + d.slice(0, 2) + ") " + d.slice(2);
      if (d.length > 7) r = "(" + d.slice(0, 2) + ") " + d.slice(2, 7) + "-" + d.slice(7);
      inp.value = r;
    });
  });

  // Envio: valida, grava (se configurado) e abre o WhatsApp com a mensagem pronta
  document.querySelectorAll("form.form-agendar").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var erro = form.querySelector(".erro");
      erro.textContent = "";
      if (form.querySelector(".hp input").value) return; // robô
      var nome = form.nome.value.trim();
      var tel = form.telefone.value.replace(/\D/g, "");
      var unidade = form.unidade.value;
      var proc = form.procedimento.value;
      var exp = (form.querySelector("[name=experiencia]:checked") || {}).value || "";
      if (nome.length < 2) { erro.textContent = "Informe seu nome."; form.nome.focus(); return; }
      if (tel.length < 10) { erro.textContent = "Informe um telefone com DDD."; form.telefone.focus(); return; }
      if (!unidade) { erro.textContent = "Escolha a unidade de preferência."; form.unidade.focus(); return; }
      if (!form.consentimento.checked) { erro.textContent = "Marque a autorização de contato para continuar."; return; }

      var dados = { nome: nome, telefone: tel, unidade: unidade, procedimento: proc, experiencia: exp, pagina: location.pathname, data: new Date().toISOString() };
      if (LEAD_ENDPOINT) {
        try { fetch(LEAD_ENDPOINT, { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(dados) }); } catch (x) {}
      }
      if (window.gtag) window.gtag("event", "generate_lead", { unidade: unidade, procedimento: proc });

      var msg = "Olá! Vim pelo site. Sou " + nome + " e quero agendar minha avaliação gratuita" +
        (unidade && unidade !== "Tanto faz" ? " na unidade " + unidade : "") + "." +
        (proc && proc !== "Ainda não sei" ? " Interesse: " + proc + "." : "") +
        (exp ? " " + exp + "." : "");
      window.open("https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
      form.reset();
      fecharModal();
    });
  });

  // Instagram: só carrega o script quando a seção chega perto da tela (deixa o site mais rápido)
  var insta = document.querySelector(".insta");
  if (insta) {
    var carregarInsta = function () {
      if (window.__instaCarregado) return; window.__instaCarregado = true;
      var s = document.createElement("script"); s.async = true; s.src = "https://www.instagram.com/embed.js";
      document.body.appendChild(s);
    };
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (ents) { if (ents.some(function (e) { return e.isIntersecting; })) { carregarInsta(); io.disconnect(); } }, { rootMargin: "600px" });
      io.observe(insta);
    } else { carregarInsta(); }
  }

  // Botões diretos de WhatsApp (sem formulário)
  document.querySelectorAll("[data-whats]").forEach(function (el) {
    el.setAttribute("href", "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(el.getAttribute("data-whats") || "Olá! Vim pelo site e gostaria de mais informações."));
    el.setAttribute("target", "_blank");
    el.setAttribute("rel", "noopener");
  });
})();
