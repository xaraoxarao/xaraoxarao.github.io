/* XARÃO · utilidades das páginas de cliente: diálogos acessíveis e PDFs protegidos */
(function () {
  "use strict";
  var SALT = window.__XSALT;

  /* ---------- Diálogos: recebem, contêm e devolvem o foco ---------- */
  var SEL = 'a[href],button:not([disabled]),input:not([disabled]):not([type=hidden]),select,textarea,iframe,[tabindex]:not([tabindex="-1"])';
  var stack = [];
  function tabbables(d) {
    return Array.prototype.filter.call(d.querySelectorAll(SEL), function (el) {
      return !el.closest("[hidden]") && el.getClientRects().length > 0 && getComputedStyle(el).visibility !== "hidden";
    });
  }
  function inertOthers(d, on) {
    Array.prototype.forEach.call(document.body.children, function (el) {
      if (el === d || el.contains(d) || el.tagName === "SCRIPT" || el.classList.contains("xsr")) return;
      if (on) { if (!el.inert) { el.inert = true; el.setAttribute("data-xinert", ""); } }
      else if (el.hasAttribute("data-xinert")) { el.inert = false; el.removeAttribute("data-xinert"); }
    });
  }
  function open(d, trigger, focusEl) {
    if (stack.some(function (x) { return x.d === d; })) return;
    if (stack.length) inertOthers(stack[stack.length - 1].d, false);
    stack.push({ d: d, ret: trigger || document.activeElement });
    d.hidden = false;
    inertOthers(d, true);
    document.body.classList.add("lock");
    if (trigger && trigger.setAttribute && trigger.hasAttribute("aria-expanded")) trigger.setAttribute("aria-expanded", "true");
    var f = focusEl || tabbables(d)[0] || d;
    if (f === d && !d.hasAttribute("tabindex")) d.setAttribute("tabindex", "-1");
    f.focus({ preventScroll: true });
  }
  function close(d, restore) {
    var i = -1;
    stack.forEach(function (x, j) { if (x.d === d) i = j; });
    d.hidden = true;
    if (i < 0) return;
    var ret = stack.splice(i, 1)[0].ret;
    inertOthers(d, false);
    if (stack.length) inertOthers(stack[stack.length - 1].d, true);
    else document.body.classList.remove("lock");
    if (ret && ret.hasAttribute && ret.hasAttribute("aria-expanded")) ret.setAttribute("aria-expanded", "false");
    if (restore !== false && ret && ret.isConnected && !ret.closest("[hidden]")) ret.focus({ preventScroll: true });
  }
  window.addEventListener("keydown", function (e) {
    var top = stack[stack.length - 1];
    if (!top) return;
    if (e.key === "Escape") {
      e.preventDefault(); e.stopImmediatePropagation();
      (top.d.__xclose || function () { close(top.d); })();
      return;
    }
    if (e.key !== "Tab") return;
    var t = tabbables(top.d);
    if (!t.length) { e.preventDefault(); return; }
    var first = t[0], last = t[t.length - 1], a = document.activeElement, inside = top.d.contains(a);
    if (e.shiftKey && (a === first || !inside)) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && (a === last || !inside)) { e.preventDefault(); first.focus(); }
  }, true);
  // links que funcionam como botão respondem também à barra de espaço
  document.addEventListener("keydown", function (e) {
    if (e.key !== " ") return;
    var el = e.target;
    if (el && el.tagName === "A" && el.getAttribute("role") === "button") { e.preventDefault(); el.click(); }
  });
  window.XD = { open: open, close: close, isOpen: function (d) { return stack.some(function (x) { return x.d === d; }); } };

  /* ---------- PDFs protegidos: baixam no primeiro clique ---------- */
  var live = document.createElement("p");
  live.className = "xsr"; live.setAttribute("role", "status"); live.setAttribute("aria-live", "polite");
  function say(t) { live.textContent = ""; setTimeout(function () { live.textContent = t; }, 50); }
  function key() {
    var k = null;
    try { k = sessionStorage.getItem("xarao:" + SALT) || localStorage.getItem("xarao:" + SALT); } catch (e) {}
    return k || window.__xk || null;
  }
  function hex(h) { var a = new Uint8Array(h.length / 2); for (var i = 0; i < a.length; i++) a[i] = parseInt(h.substr(i * 2, 2), 16); return a; }
  async function fetchPdf(url) {
    var k = key();
    if (!k) throw new Error("sessao");
    var r = await fetch(url, { cache: "force-cache" });
    if (!r.ok) throw new Error("http " + r.status);
    var buf = new Uint8Array(await r.arrayBuffer());
    var ck = await crypto.subtle.importKey("raw", hex(k), "AES-GCM", false, ["decrypt"]);
    var out = await crypto.subtle.decrypt({ name: "AES-GCM", iv: buf.subarray(0, 12) }, ck, buf.subarray(12));
    return new Blob([out], { type: "application/pdf" });
  }
  async function download(a) {
    if (a.getAttribute("aria-busy") === "true") return;
    var name = a.getAttribute("data-name");
    a.setAttribute("aria-busy", "true"); a.classList.add("xwait");
    say("Preparando o PDF.");
    try {
      var blob = await fetchPdf(a.getAttribute("data-xpdf"));
      var u = URL.createObjectURL(blob), d = document.createElement("a");
      d.href = u; d.download = name; d.style.display = "none";
      document.body.appendChild(d); d.click(); d.remove();
      setTimeout(function () { URL.revokeObjectURL(u); }, 120000);
      say("Download iniciado: " + name + ".");
    } catch (err) {
      say("Não foi possível baixar o PDF agora.");
      alert(err.message === "sessao"
        ? "Sua sessão terminou. Abra a página novamente e digite a senha para baixar o PDF."
        : "Não foi possível baixar o PDF agora. Verifique a conexão e tente de novo.");
    } finally {
      a.removeAttribute("aria-busy"); a.classList.remove("xwait");
    }
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-xpdf]");
    if (!a) return;
    e.preventDefault();
    download(a);
  });
  window.XPDF = { download: download };
  /* ---------- Imagens que são links: recebem o nome do link de texto ao lado ---------- */
  function clean(t) { return (t || "").replace(/[↗↓→+]/g, "").replace(/\s+/g, " ").trim(); }
  function nameImageLinks() {
    Array.prototype.forEach.call(document.querySelectorAll("a[href]"), function (a) {
      if (a.hasAttribute("aria-label") || clean(a.textContent)) return;
      var img = a.querySelector("img");
      if (!img || clean(img.getAttribute("alt"))) return;
      var box = a.closest("figure, article, li") || a.parentElement;
      var twin = Array.prototype.find.call(box.querySelectorAll("a[href]"), function (x) {
        return x !== a && x.getAttribute("href") === a.getAttribute("href") && clean(x.textContent);
      });
      var title = box.querySelector("figcaption b, .cv b, b, h3, h4");
      var parts = [twin ? clean(twin.textContent) : "", title ? clean(title.textContent) : ""].filter(Boolean);
      if (parts.length) a.setAttribute("aria-label", parts.join(": "));
    });
  }
  function mount() { document.body.appendChild(live); nameImageLinks(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
})();
