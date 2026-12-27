// Dialect page: entry filters, table panels, glyph drawing.
(function () {
  "use strict";

  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  // the glyphs are drawn first and one table at a time, so that an error elsewhere on the page (or in another table) never leaves the grids empty
  document.querySelectorAll("table.glyphs, table.keygrid[data-width], .keydraw[data-width]").forEach(function (t) {
    try { draw(t); } catch (e) { console.error("glyphs not drawn", t.id || t.className, e); }
  });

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

  // option of a character table: only the glyphs that differ from the base set
  function table(id) { return document.getElementById(id); }
  document.querySelectorAll("input[data-only-diff]").forEach(function (box) {
    box.addEventListener("change", function () { table(box.dataset.onlyDiff).classList.toggle("only-diff", box.checked); });
  });
  // ---------------------------------------------------------------- popup of a glyph (rule A39)
  // the cell has data-pop (JSON): glyph or label enlarged, code, name, then only the fields the cell has; a control code
  // lists its action for each mode. Opens on click (no hover), a second click on the same cell, Escape or a click elsewhere closes it.
  var pop = null, popTimer = null;
  function pf(dl, label, node) {
    var dt = document.createElement("dt"), dd = document.createElement("dd");
    dt.textContent = label;
    if (typeof node === "string") dd.textContent = node; else dd.appendChild(node);
    dl.appendChild(dt); dl.appendChild(dd);
  }
  var popCell = null;
  function popClose() { if (pop) { pop.remove(); pop = null; } popCell = null; }
  function popToggle(td, open) {      // a click opens the popup of the cell, a second click on the same cell closes it
    if (pop && popCell === td) { popClose(); return; }
    open(td); popCell = td;
  }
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
    h.textContent = "Code " + data.c + " "; var sm = document.createElement("small"); sm.textContent = "$" + ("0" + data.c.toString(16).toUpperCase()).slice(-2); h.appendChild(sm);
    tt.appendChild(h);
    if (data.t) { var sb = document.createElement("p"); sb.className = "gp-sub"; sb.textContent = data.t; tt.appendChild(sb); }
    hd.appendChild(gl); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.k) pf(dl, "Kind", data.k);
    if (data.sc !== null && data.sc !== undefined) pf(dl, "Screen code", String(data.sc));
    if (data.g !== undefined && data.g !== "") pf(dl, "Glyph", data.g + " of the set");
    if (data.hw) pf(dl, "Effect", data.hw);
    if (data.kw) pf(dl, "Keyword", data.kw);
    if (data.u) pf(dl, "Unicode", data.u);
    if (data.nu) pf(dl, "Unicode", "No Unicode equivalent" + (typeof data.nu === "string" ? ": " + data.nu : ""));
    if (data.pua) pf(dl, "Private code point", data.pua);
    if (data.inv !== null && data.inv !== undefined) pf(dl, "Inverse of", String(data.inv));
    if (data.asc) pf(dl, "ASCII", data.asc);
    if (data.un) pf(dl, "Not used", data.un);
    if (data.col) {
      var sp = document.createElement("span"), sw = document.createElement("span");
      sw.className = "gp-sw"; sw.style.background = data.col.rgb; sp.appendChild(sw); sp.appendChild(document.createTextNode(data.col.name || data.col.rgb));
      pf(dl, "Colour", sp);
    } else { var tbl = td.closest("table"); if (tbl && tbl.dataset.cb) pf(dl, "Colour", tbl.dataset.cb.replace(/^Colour: /, "")); }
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
    if (data.ac) pf(dl, "Action", data.ac);          // a printable code that also does something (Altair: @ cancels the line)
    var tb0 = td.closest("table.glyphs"), std = null;
    try { std = tb0 && tb0.dataset.std ? JSON.parse(tb0.dataset.std) : null; } catch (e) {}
    if (std && cv) {                              // the glyph as each video standard shows it: the same top row, fewer rows when the standard has fewer (rule A45)
      var sbox = document.createElement("div"), scale = cv.height / (+tb0.dataset.height || cv.height);
      sbox.className = "gp-std";
      std.forEach(function (s) {
        var cell = document.createElement("div"), cc = document.createElement("canvas"), n = Math.min(s[1], +tb0.dataset.height || s[1]);
        cc.width = cv.width; cc.height = Math.round(n * scale);
        cc.style.width = cc.width * 2 + "px"; cc.style.height = cc.height * 2 + "px";
        cc.getContext("2d").drawImage(cv, 0, 0, cv.width, cc.height, 0, 0, cv.width, cc.height);
        var box = document.createElement("div"); box.className = "gp-std-cv"; box.style.height = cv.height * 2 + "px"; box.appendChild(cc);
        var lb = document.createElement("span"); lb.textContent = s[0];
        cell.appendChild(box); cell.appendChild(lb); sbox.appendChild(cell);
      });
      pf(dl, "On the screen", sbox);
    }
    if (data.typed && data.typed.length) {
      var kb = document.createElement("div");          // one way of typing it per line
      data.typed.forEach(function (t) {
        var line = document.createElement("div");
        t.split(" + ").forEach(function (part, j) {
          if (j) line.appendChild(document.createTextNode(" + "));
          var k = document.createElement("kbd"); k.textContent = part; line.appendChild(k);
        });
        kb.appendChild(line);
      });
      pf(dl, "Typed as", kb);
    }
    if (data.vt && data.vt.length) {             // A46: the symbol is typed as a token
      var vb = document.createElement("div");
      var nt = document.createElement("div"); nt.textContent = "Not typed as this code."; vb.appendChild(nt);
      data.vt.forEach(function (t) {
        var line = document.createElement("div");
        t[0].split(" + ").forEach(function (part, j) {
          if (j) line.appendChild(document.createTextNode(" + "));
          var k = document.createElement("kbd"); k.textContent = part; line.appendChild(k);
        });
        line.appendChild(document.createTextNode(" gives token " + t[1]));
        vb.appendChild(line);
      });
      pf(dl, "Typed as", vb);
    }
    if (data.alt && data.alt.length) {           // the glyph in each set of the machine (rule A43)
      var tb = td.closest("table.glyphs"), alt = document.createElement("span");
      data.alt.forEach(function (a) {
        var row = document.createElement("div"), hostEl = document.createElement("span");
        ["width", "height", "colorHi", "colorLo", "dotHi", "dotLo", "palette"].forEach(function (k) { if (tb && tb.dataset[k] !== undefined) hostEl.dataset[k] = tb.dataset[k]; });
        var c3 = document.createElement("canvas"); c3.dataset.b = a.b; if (a.c) c3.dataset.color = a.c; if (a.i) c3.dataset.inverse = "1";
        c3.className = "gp-canvas"; hostEl.appendChild(c3); pop.appendChild(hostEl); draw(hostEl);
        row.appendChild(c3); pop.removeChild(hostEl);
        var nm = document.createElement("span"); nm.textContent = a.n + (a.s === data.cur ? " (shown)" : "");
        if (a.s === data.cur) nm.style.fontWeight = "700";
        row.appendChild(nm); alt.appendChild(row);
      });
      pf(dl, "In the sets", alt);
    }
    if (data.ev) pf(dl, "Evidence", {t: "tested", m: "from the manual, not tested", i: "inferred, not tested"}[data.ev] || data.ev);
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
  }
  document.querySelectorAll("table.glyphs td[data-pop]").forEach(function (td) {
    td.addEventListener("click", function (e) { e.stopPropagation(); popToggle(td, popOpen); });
  });
  // ---------------------------------------------------------------- keyboard planes and key popup (rule A42)
  // each keyboard grid has one table per plane (div.plane); the Plane menu shows one of them. The popup of a key
  // (data-kpop: label, position, planes) lists the key in every plane and marks the one on view.
  function kpopOpen(td) {
    var data;
    try { data = JSON.parse(td.dataset.kpop); } catch (e) { return; }
    popClose();
    var box = td.closest(".keyplanes"), sel = box && box.querySelector(".plane-select");
    var cur = sel ? sel.options[sel.selectedIndex].textContent.replace(/ \(keycap\)$/, "") : null;
    if (!sel) { var only = data.pl.length === 1 ? data.pl[0].p : null; cur = only; }
    var host = td.closest("dialog") || document.body, kd = td.closest(".keydraw");
    pop = document.createElement("div"); pop.className = "gpop";
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div");
    var h = document.createElement("p"); h.className = "gp-title"; h.textContent = "Key " + data.k; tt.appendChild(h);
    if (data.w) { var sb = document.createElement("p"); sb.className = "gp-sub"; sb.textContent = data.w; tt.appendChild(sb); }
    hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    data.pl.forEach(function (p) {
      var dt = document.createElement("dt"), dd = document.createElement("dd");
      dt.textContent = p.p;
      p.v.forEach(function (v, i) {
        var line = document.createElement("div");
        if (v.g && kd) {            // the glyph, drawn by the same code as the tables
          var hostEl = document.createElement("span");
          ["width", "height", "colorHi", "colorLo", "dotHi", "dotLo", "palette"].forEach(function (k) { if (kd.dataset[k] !== undefined) hostEl.dataset[k] = kd.dataset[k]; });
          var cv = document.createElement("canvas"); cv.dataset.b = v.g; if (v.gc) cv.dataset.color = v.gc; if (v.gi) cv.dataset.inverse = "1";
          cv.className = "gp-canvas"; hostEl.appendChild(cv); line.appendChild(hostEl); pop.appendChild(hostEl); draw(hostEl); line.appendChild(cv); pop.removeChild(hostEl);
        }
        var t = [];
        if (v.kw) { var kb = document.createElement("b"); kb.textContent = v.kw + " "; line.appendChild(kb); }
        if (v.c !== undefined) t.push("code " + v.c + " ($" + v.h + ")" + (v.a ? " " + v.a : ""));
        if (v.rw) t.push("read with " + v.rw);
        if (v.n) t.push(v.n);
        line.appendChild(document.createTextNode(t.join(", ")));
        dd.appendChild(line);
      });
      if (p.p === cur) { dt.className = "kplane cur"; dd.className = "kplane cur"; }
      dl.appendChild(dt); dl.appendChild(dd);
    });
    pop.appendChild(dl); host.appendChild(pop);
    var r = td.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.right + 6, window.innerWidth - pr.width - 8), y = Math.min(Math.max(8, r.top), window.innerHeight - pr.height - 8);
    if (x < 8 || r.right + 6 + pr.width > window.innerWidth) x = Math.max(8, r.left - pr.width - 6);
    pop.style.left = x + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll(".keydraw .kd[data-kpop]").forEach(function (td) {
    td.addEventListener("click", function (e) { e.stopPropagation(); popToggle(td, kpopOpen); });
    td.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); popToggle(td, kpopOpen); } });
  });
  document.querySelectorAll(".setbox").forEach(function (box) {      // Set drop-down (rule A43)
    var sel = box.querySelector(".set-select");
    if (!sel) return;
    sel.addEventListener("change", function () {
      box.querySelectorAll(".setblock").forEach(function (b) { b.hidden = b.dataset.set !== sel.value; });
    });
  });
  document.querySelectorAll(".keyplanes").forEach(function (box) {
    var sel = box.querySelector(".plane-select"), cnt = box.querySelector(".plane-count");
    function show() {
      var i = sel ? sel.value : box.dataset.main;
      box.querySelectorAll(".plane").forEach(function (p) {
        var on = p.dataset.plane === String(i); p.hidden = !on;
        if (on && cnt) cnt.textContent = p.dataset.n + " keys in this plane";
      });
    }
    if (sel) { sel.addEventListener("change", show); show(); }
  });
  document.addEventListener("click", function (e) { if (pop && !pop.contains(e.target)) popClose(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") popClose(); });
})();
