// Dialect page: entry filters, table panels, glyph drawing.
(function () {
  "use strict";

  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  // ---------------------------------------------------------------- entries
  var selCat = document.getElementById("filter-category");
  var text = document.getElementById("filter-text");
  var count = document.getElementById("count");
  var KEY = "b2b-entry-category";

  // menu value: "CATEGORY" or "CATEGORY:CLASS" (operator classes)
  function filter() {
    var parts = selCat.value.split(":"), c = parts[0], cl = parts[1] || "";
    var q = norm(text.value.trim()), seen = {};
    document.querySelectorAll("section.category-entries").forEach(function (sec) {
      var rows = 0;
      var catOk = !c || sec.dataset.category === c;
      sec.querySelectorAll("table.entries").forEach(function (t) {
        var n = 0;
        var clOk = catOk && (!cl || t.dataset.class === cl);
        t.querySelectorAll("tr[data-text]").forEach(function (tr) {
          var ok = clOk && (!q || norm(tr.dataset.text).indexOf(q) >= 0);
          tr.hidden = !ok;
          if (ok) { n++; seen[tr.dataset.entry] = 1; }
        });
        t.hidden = !n;
        var sg = t.closest(".subgroup");
        if (sg) sg.hidden = !n;
        rows += n;
      });
      sec.hidden = !rows;
    });
    var total = Object.keys(seen).length;
    count.textContent = "Showing " + total + " of " + (count.dataset.total || total);
    try { sessionStorage.setItem(KEY, selCat.value); } catch (e) {}
  }
  if (selCat) {
    try {
      var saved = sessionStorage.getItem(KEY);
      if (saved && selCat.querySelector('option[value="' + saved + '"]')) selCat.value = saved;
    } catch (e) {}
    selCat.addEventListener("change", filter);
    text.addEventListener("input", filter);
    filter();
  }

  // ---------------------------------------------------------------- panels
  function open(id, updateAddress) {
    var d = document.getElementById(id);
    if (!d || d.tagName !== "DIALOG") return false;
    document.querySelectorAll("dialog[open]").forEach(function (x) { x.close(); });
    d.showModal();
    if (updateAddress) history.replaceState(null, "", "#" + id);
    return true;
  }
  document.querySelectorAll("a[data-panel]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      if (open(a.getAttribute("href").slice(1), true)) e.preventDefault();
    });
  });
  document.querySelectorAll("dialog.panel").forEach(function (d) {
    d.querySelector(".close").addEventListener("click", function () { d.close(); });
    d.addEventListener("click", function (e) { if (e.target === d) d.close(); });   // click outside
    d.addEventListener("close", function () {
      if (location.hash === "#" + d.id) history.replaceState(null, "", location.pathname + location.search);
    });
  });
  // arriving from another link (e.g. "precedence table" or the token search)
  if (location.hash) open(location.hash.slice(1), false);
  window.addEventListener("hashchange", function () { open(location.hash.slice(1), false); });

  // ---------------------------------------------------------------- glyphs
  // draws (or redraws) the glyphs of a table. Colour in the row bits (row_bits character sets): the index is in
  // color-hi..color-lo of the row byte, the dots in dot-hi..dot-lo (the leftmost pixel is dot-hi), palette = RGB by
  // index; the cell is as wide as the dot bits. data-cut = rows the video hardware shows (charset_display, NTSC of the COMX-35: 8 of 9): the others are dimmed.
  function draw(t) {
    var w = +t.dataset.width, h = +t.dataset.height;
    var rb = t.dataset.colorHi !== undefined, dotHi, dotLo, cHi, cLo, pal;
    if (rb) {
      dotHi = +t.dataset.dotHi; dotLo = +t.dataset.dotLo; cHi = +t.dataset.colorHi; cLo = +t.dataset.colorLo;
      try { pal = JSON.parse(t.dataset.palette); } catch (e) { rb = false; }
    }
    var rowBytes = Math.ceil(w / 8);
    if (rb) w = Math.min(w, dotHi - dotLo + 1);
    var shown = h, cut = t.dataset.cut ? +t.dataset.cut : 0;     // rows beyond cut are not shown by the video standard with fewer rows (NTSC of the COMX-35): dimmed
    // one scale for both axes, so the glyph keeps its shape (8x8 -> 3, 5x7 -> 3, 8x16 -> 2); not changed by the options
    var scale = Math.max(1, Math.round(24 / Math.max(w, h)));
    t.querySelectorAll("canvas[data-b]").forEach(function (cv) {
      var hex = cv.dataset.b, inv = cv.dataset.inverse === "1";   // inverted by the hardware
      cv.width = w * scale; cv.height = shown * scale;
      cv.style.width = cv.width + "px"; cv.style.height = cv.height + "px";
      var ctx = cv.getContext("2d");
      var plain = getComputedStyle(cv).color;
      if (rb || cv.dataset.color) {                       // coloured glyphs: a neutral grey, so that white and black both show
        ctx.fillStyle = "#808080";
        ctx.fillRect(0, 0, cv.width, cv.height);
      }
      ctx.fillStyle = cv.dataset.color || plain;          // fixed colour of the glyph (glyph character sets)
      for (var y = 0; y < shown; y++) {
        ctx.globalAlpha = cut && y >= cut ? 0.3 : 1;
        if (rb) {
          var byte = parseInt(hex.substr(y * 2, 2), 16);
          var idx = (byte >> cLo) & ((1 << (cHi - cLo + 1)) - 1);
          ctx.fillStyle = (pal && pal[idx]) || plain;
          for (var px = 0; px < w && dotHi - px >= dotLo; px++) {
            if (!!(byte & (1 << (dotHi - px))) !== inv) ctx.fillRect(px * scale, y * scale, scale, scale);
          }
          continue;
        }
        for (var k = 0; k < rowBytes; k++) {
          var b = parseInt(hex.substr((y * rowBytes + k) * 2, 2), 16);
          for (var x = 0; x < 8 && k * 8 + x < w; x++) {
            if (!!(b & (0x80 >> x)) !== inv) ctx.fillRect((k * 8 + x) * scale, y * scale, scale, scale);
          }
        }
      }
    });
  }
  document.querySelectorAll("table.glyphs, table.keygrid[data-width]").forEach(draw);

  // option of a character table: only the glyphs that differ from the base set
  function table(id) { return document.getElementById(id); }
  document.querySelectorAll("input[data-only-diff]").forEach(function (box) {
    box.addEventListener("change", function () { table(box.dataset.onlyDiff).classList.toggle("only-diff", box.checked); });
  });
  // ---------------------------------------------------------------- popup of a glyph (rule A39)
  // the cell has data-pop (JSON): glyph or label enlarged, code, name, then only the fields the cell has; a control code
  // lists its action for each mode. Opens on hover or click, closes with Escape, a click elsewhere or leaving the cell.
  var pop = null, popTimer = null;
  function pf(dl, label, node) {
    var dt = document.createElement("dt"), dd = document.createElement("dd");
    dt.textContent = label;
    if (typeof node === "string") dd.textContent = node; else dd.appendChild(node);
    dl.appendChild(dt); dl.appendChild(dd);
  }
  function popClose() { if (pop) { pop.remove(); pop = null; } }
  function popOpen(td) {
    var data;
    try { data = JSON.parse(td.dataset.pop); } catch (e) { return; }
    popClose();
    var host = td.closest("dialog") || document.body;
    pop = document.createElement("div");
    pop.className = "gpop";
    var hd = document.createElement("div"); hd.className = "gp-head";
    var gl = document.createElement("div"); gl.className = "gp-glyph";
    var cv = td.querySelector("canvas");
    if (cv) {
      var c2 = document.createElement("canvas"), z = Math.max(1, Math.floor(40 / Math.max(cv.width, cv.height)));
      c2.width = cv.width; c2.height = cv.height; c2.style.width = cv.width * z + "px"; c2.style.height = cv.height * z + "px";
      c2.getContext("2d").drawImage(cv, 0, 0); gl.appendChild(c2);
    } else { var tk = td.querySelector(".token"); gl.textContent = tk ? tk.textContent : ""; gl.classList.add("gp-text"); }
    var tt = document.createElement("div");
    var h = document.createElement("p"); h.className = "gp-title";
    h.textContent = "Code " + data.c + " "; var sm = document.createElement("small"); sm.textContent = "$" + data.h; h.appendChild(sm);
    tt.appendChild(h);
    if (data.t) { var sb = document.createElement("p"); sb.className = "gp-sub"; sb.textContent = data.t; tt.appendChild(sb); }
    hd.appendChild(gl); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.k) pf(dl, "Kind", data.k);
    if (data.sc !== null && data.sc !== undefined) pf(dl, "Screen code", String(data.sc));
    if (data.g) pf(dl, "Glyph", data.g);
    if (data.hw) pf(dl, "Effect", data.hw);
    if (data.kw) pf(dl, "Keyword", data.kw);
    if (data.u) pf(dl, "Unicode", data.u);
    if (data.nu) pf(dl, "Unicode", data.nu);
    if (data.pua) pf(dl, "Private code point", data.pua);
    if (data.inv !== null && data.inv !== undefined) pf(dl, "Inverse of", String(data.inv));
    if (data.asc) pf(dl, "ASCII", data.asc);
    if (data.un) pf(dl, "Not used", data.un);
    if (data.col) {
      var sp = document.createElement("span"), sw = document.createElement("span");
      sw.className = "gp-sw"; sw.style.background = data.col.rgb; sp.appendChild(sw); sp.appendChild(document.createTextNode(data.col.name || data.col.rgb));
      pf(dl, "Colour", sp);
    } else if (data.cb) pf(dl, "Colour", data.cb.replace(/^Colour: /, ""));
    if (data.attrs && data.attrs.length) {
      var at = document.createElement("span");
      data.attrs.forEach(function (a, i) {
        if (i) at.appendChild(document.createElement("br"));
        if (a.rgb) { var w = document.createElement("span"); w.className = "gp-sw"; w.style.background = a.rgb; at.appendChild(w); }
        at.appendChild(document.createTextNode(a.label + (a.following ? " (for the following cells)" : "")));
      });
      pf(dl, "Attributes", at);
    }
    if (data.sn) pf(dl, "Notes", data.sn);
    if (data.pb) {
      var f = data.pb.first, m = data.pb.more, txt;
      if (f.length) txt = "character code " + f[0] + (m.length ? " (and " + m.join(", ") + ")" : "");
      else if (m.length) txt = (m.length > 1 ? "character codes " : "character code ") + m.join(", ");
      else txt = "no character code";
      pf(dl, "Printed by", txt);
    }
    (data.ctl || []).forEach(function (r) { pf(dl, r.m || "Action", r.a); });
    if (data.typed && data.typed.length) {
      var kb = document.createElement("span");
      data.typed.forEach(function (t, i) {
        if (i) kb.appendChild(document.createTextNode(", "));
        t.split(" + ").forEach(function (part, j) {
          if (j) kb.appendChild(document.createTextNode(" + "));
          var k = document.createElement("kbd"); k.textContent = part; kb.appendChild(k);
        });
      });
      pf(dl, "Typed as", kb);
    }
    if (data.ev) pf(dl, "Evidence", data.ev);
    pop.appendChild(dl);
    if (data.ctl && data.ctl.length && document.getElementById("control-codes")) {
      var a = document.createElement("a"); a.href = "#control-codes"; a.className = "gp-link"; a.textContent = "Details in the control codes table";
      a.addEventListener("click", function (e) { e.preventDefault(); popClose(); document.getElementById("control-codes").scrollIntoView(); });
      pop.appendChild(a);
    }
    host.appendChild(pop);
    var r = td.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.right + 6, window.innerWidth - pr.width - 8), y = Math.min(Math.max(8, r.top), window.innerHeight - pr.height - 8);
    if (x < 8 || r.right + 6 + pr.width > window.innerWidth) x = Math.max(8, r.left - pr.width - 6);
    pop.style.left = x + "px"; pop.style.top = y + "px";
    pop.addEventListener("mouseenter", function () { clearTimeout(popTimer); });
    pop.addEventListener("mouseleave", function () { popTimer = setTimeout(popClose, 150); });
  }
  document.querySelectorAll("table.glyphs td[data-pop]").forEach(function (td) {
    td.addEventListener("mouseenter", function () { clearTimeout(popTimer); popOpen(td); });
    td.addEventListener("mouseleave", function () { popTimer = setTimeout(popClose, 150); });
    td.addEventListener("click", function (e) { e.stopPropagation(); popOpen(td); });
  });
  document.addEventListener("click", function (e) { if (pop && !pop.contains(e.target)) popClose(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") popClose(); });
})();
