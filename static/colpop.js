// Popup of the cells of the colour and palette grids (rule A66), shared by the machine page and the dialect page.
(function () {
  "use strict";
  var pop = null, cell = null;
  function close() { if (pop) { pop.remove(); pop = null; } cell = null; }
  function pf(dl, label, node) {
    var dt = document.createElement("dt"), dd = document.createElement("dd");
    dt.textContent = label;
    if (typeof node === "string") dd.textContent = node; else dd.appendChild(node);
    dl.appendChild(dt); dl.appendChild(dd);
  }
  function srcSpan(list) {
    var sp = document.createElement("span");
    list.forEach(function (s, i) {
      if (i) sp.appendChild(document.createTextNode(" "));
      var m = document.createElement("span"); m.className = "ref"; m.textContent = "[" + s[0] + "]"; m.title = s[1]; sp.appendChild(m);
    });
    return sp;
  }
  function open(td) {
    var data;
    try { data = JSON.parse(td.dataset.colpop); } catch (e) { return; }
    close();
    var host = td.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div"), h = document.createElement("p"); h.className = "gp-title";
    var sw = document.createElement("span"); sw.className = "gp-sw"; sw.style.background = data.rgb || "transparent"; h.appendChild(sw);
    h.appendChild(document.createTextNode(data.n + " "));
    if (data.e) { var m = document.createElement("span"); m.className = "evm" + (data.f ? " evm-v" : ""); m.textContent = data.e; h.appendChild(m); }
    tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.p) pf(dl, "Palette", data.p + (data.cd ? " · " + data.cd : ""));
    if (data.i !== undefined) pf(dl, "Index", String(data.i) + (data.h ? " (" + data.h.toLowerCase() + ")" : ""));
    if (data.sel) pf(dl, "Selected by", data.sel);
    if (data.c !== undefined) pf(dl, "Colour code", String(data.c) + " ($" + ("0" + Number(data.c).toString(16).toUpperCase()).slice(-2) + ")");
    if (data.rgb) {
      var rg = document.createElement("span"); rg.textContent = data.rgb.toUpperCase();
      if (data.dv) { var tg = document.createElement("span"); tg.className = "tag"; tg.textContent = "derived"; rg.appendChild(document.createTextNode(" ")); rg.appendChild(tg); }
      pf(dl, "RGB", rg);
    }
    if (data.l !== undefined) pf(dl, "Luminance", data.l + " %");
    if (data.g) pf(dl, "Group", data.g + (!data.p && data.cd ? " · " + data.cd : ""));
    if (data.rl) pf(dl, "Role", data.rl);
    if (data.ae) pf(dl, "With attributes", data.ae);
    if (data.nt) pf(dl, "Notes", data.nt);
    if (data.src && data.src.length) pf(dl, "Source", srcSpan(data.src));
    pop.appendChild(dl); host.appendChild(pop);
    var r = td.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.right + 6, window.innerWidth - pr.width - 8), y = Math.min(Math.max(8, r.top), window.innerHeight - pr.height - 8);
    if (x < 8 || r.right + 6 + pr.width > window.innerWidth) x = Math.max(8, r.left - pr.width - 6);
    pop.style.left = x + "px"; pop.style.top = y + "px";
    cell = td;
  }
  document.querySelectorAll("button.cc[data-colpop]").forEach(function (b) {
    b.addEventListener("click", function () { if (pop && cell === b) close(); else open(b); });
  });
  document.addEventListener("click", function (e) { if (pop && !e.target.closest("button.cc[data-colpop]") && !pop.contains(e.target)) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
})();
