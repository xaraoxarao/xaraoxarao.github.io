/* XARÃO · porta de acesso das páginas de cliente
   Mesma cifra de antes (PBKDF2 600 mil iterações + AES), com três mudanças:
   - a chave derivada nunca vai para a URL; a sessão fica no sessionStorage desta aba;
   - "Lembrar neste aparelho" grava em localStorage por cliente (não apaga o de outro cliente);
   - o formulário é acessível (rótulo, botão de mostrar senha, foco visível). */
(function () {
  "use strict";
  var C = window.__XGATE; // {salt, payload, days}
  var subtle = crypto.subtle, enc = new TextEncoder();
  var SK = "xarao:" + C.salt, EK = "xarao:exp:" + C.salt;

  function hex(h) { var a = new Uint8Array(h.length / 2); for (var i = 0; i < a.length; i++) a[i] = parseInt(h.substr(i * 2, 2), 16); return a; }
  function tohex(b) { return Array.prototype.map.call(new Uint8Array(b), function (x) { return ("0" + x.toString(16)).slice(-2); }).join(""); }
  function b64(s) { var bin = atob(s), a = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i); return a; }
  async function pbkdf2(pw, it, hash) {
    var k = await subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveBits"]);
    return tohex(await subtle.deriveBits({ name: "PBKDF2", hash: hash, iterations: it, salt: enc.encode(C.salt) }, k, 256));
  }
  async function hashPassword(pw) {
    var h = await pbkdf2(pw, 1000, "SHA-1");
    h = await pbkdf2(h, 14000, "SHA-256");
    return pbkdf2(h, 585000, "SHA-256");
  }
  async function decrypt(hashed) {
    try {
      var raw = b64(C.payload), key = await subtle.importKey("raw", hex(hashed), "AES-GCM", false, ["decrypt"]);
      var out = await subtle.decrypt({ name: "AES-GCM", iv: raw.subarray(0, 12) }, key, raw.subarray(12));
      return new TextDecoder().decode(out);
    } catch (e) { return null; }
  }
  function store(kind, k, v) { try { window[kind][v === undefined ? "getItem" : "setItem"](k, v); return window[kind].getItem(k); } catch (e) { return null; } }
  function drop(kind, k) { try { window[kind].removeItem(k); } catch (e) {} }
  function clearAll() { drop("sessionStorage", SK); drop("localStorage", SK); drop("localStorage", EK); }

  // 1) a chave nunca fica na barra de endereço nem no histórico
  if (location.hash.indexOf("staticrypt_pwd") > -1) history.replaceState(null, "", location.pathname + location.search);
  // 2) sair: ?staticrypt_logout (link já em uso) ou ?sair
  var q = new URLSearchParams(location.search);
  if (q.has("staticrypt_logout") || q.has("sair")) {
    clearAll();
    try { var legacy = localStorage.getItem("staticrypt_passphrase"); if (legacy) { localStorage.removeItem("staticrypt_passphrase"); localStorage.removeItem("staticrypt_expiration"); } } catch (e) {}
    history.replaceState(null, "", location.pathname);
  }

  async function open(hashed, remember, html) {
    if (html === undefined) html = await decrypt(hashed);
    if (html === null) return false;
    store("sessionStorage", SK, hashed);
    if (remember) {
      store("localStorage", SK, hashed);
      store("localStorage", EK, String(Date.now() + C.days * 864e5));
    }
    window.__xk = hashed;
    document.open(); document.write(html); document.close();
    return true;
  }

  async function onLoad() {
    var s = store("sessionStorage", SK);
    if (s && (await open(s, false))) return;
    var exp = +store("localStorage", EK) || 0, l = store("localStorage", SK);
    if (l && exp > Date.now() && (await open(l, false))) return;
    if (l) { drop("localStorage", SK); drop("localStorage", EK); }
    // senha lembrada no formato anterior (chave única para todos os clientes): migra só se for deste cliente
    try {
      var old = localStorage.getItem("staticrypt_passphrase"), oexp = +localStorage.getItem("staticrypt_expiration") || 0;
      if (old && (!oexp || oexp > Date.now())) {
        var html = await decrypt(old);
        if (html !== null) {
          localStorage.removeItem("staticrypt_passphrase"); localStorage.removeItem("staticrypt_expiration");
          if (await open(old, true, html)) return;
        }
      }
    } catch (e) {}
    document.getElementById("staticrypt_loading").classList.add("hidden");
    document.getElementById("staticrypt_content").classList.remove("hidden");
    document.getElementById("staticrypt-remember-label").classList.remove("hidden");
    document.getElementById("staticrypt-password").focus();
  }
  window.addEventListener("load", onLoad);

  var input = document.getElementById("staticrypt-password");
  var toggle = document.getElementById("staticrypt-toggle");
  var icon = toggle.querySelector("img");
  var EYE = { closed: icon.getAttribute("src"), opened: toggle.getAttribute("data-open") };
  toggle.addEventListener("click", function () {
    var show = input.type === "password";
    input.type = show ? "text" : "password";
    icon.src = show ? EYE.opened : EYE.closed;
    var label = show ? "Esconder senha" : "Mostrar senha";
    toggle.setAttribute("aria-label", label); toggle.title = label;
    input.focus();
  });

  var busy = false;
  document.getElementById("staticrypt-form").addEventListener("submit", async function (e) {
    e.preventDefault();
    if (busy) return; busy = true;
    var btn = this.querySelector(".staticrypt-decrypt-button"); btn.setAttribute("aria-busy", "true");
    var status = document.getElementById("xstatus"); status.textContent = "Verificando a senha…";
    var ok = await open(await hashPassword(input.value), document.getElementById("staticrypt-remember").checked);
    if (!ok) {
      busy = false; btn.removeAttribute("aria-busy"); status.textContent = "";
      input.setAttribute("aria-invalid", "true");
      alert("Senha incorreta");
      input.focus(); input.select();
    }
  });
})();
