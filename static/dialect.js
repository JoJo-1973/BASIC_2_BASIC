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
  function srcSpan(list) {       // A57: the sources of a row kept in fact_source, as reference marks with a tip (title and place)
    var sp = document.createElement("span");
    list.forEach(function (s, i) {
      if (i) sp.appendChild(document.createTextNode(" "));
      var m = document.createElement("span"); m.className = "ref"; m.textContent = "[" + s[0] + "]"; m.title = s[1]; sp.appendChild(m);
    });
    return sp;
  }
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
    h.textContent = (data.sk ? "Screen code " : "Code ") + data.c + " "; var sm = document.createElement("small"); sm.textContent = "$" + ("0" + data.c.toString(16).toUpperCase()).slice(-2); h.appendChild(sm);
    if (data.role) { var rl = document.createElement("span"); rl.className = "gp-role"; rl.textContent = data.role; h.appendChild(rl); }          // A62
    tt.appendChild(h);
    if (data.t) { var sb = document.createElement("p"); sb.className = "gp-sub"; sb.textContent = data.t; tt.appendChild(sb); }
    hd.appendChild(gl); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.ln) pf(dl, "Long name", data.ln);
    if (data.k) pf(dl, "Kind", data.k);
    if (data.sc !== null && data.sc !== undefined) pf(dl, "Screen code", String(data.sc) + (data.prim !== null && data.prim !== undefined ? " (primary: code " + data.prim + ")" : ""));
    if (data.g !== undefined && data.g !== "") pf(dl, "Glyph", data.g + " of the set");
    if (data.gev) {          // A61: the reliability of the glyph image, apart from that of the code
      var ge = document.createElement("span"), gm = document.createElement("span");
      gm.className = "evm" + (data.gvf ? " evm-v" : ""); gm.textContent = data.gev.charAt(0); ge.appendChild(gm);
      ge.appendChild(document.createTextNode({TESTED: "tested", MANUAL: "from the manual, not tested", INFERRED: "inferred, not tested"}[data.gev] || data.gev));
      pf(dl, "Glyph image", ge);
    }
    if (data.same) pf(dl, "Same glyph as", data.same);
    if (data.hw) pf(dl, "Effect", data.hw);
    if (data.kw) pf(dl, "Keyword", data.kw);
    if (data.u) pf(dl, "Unicode", data.u);
    if (data.nu) pf(dl, "Unicode", "No Unicode equivalent" + (typeof data.nu === "string" ? ": " + data.nu : ""));
    if (data.pua) pf(dl, "Private code point", data.pua);
    if (data.inv !== null && data.inv !== undefined) pf(dl, "Inverse of", String(data.inv));
    if (data.asc) pf(dl, "ASCII", data.asc);
    if (data.src && data.src.length) pf(dl, "Sources", srcSpan(data.src));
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
    if (data.fl && cv) {          // A61: the two phases of a flashing cell, side by side as the standards of A45; phase 1 is the glyph of the cell
      var fbox = document.createElement("div"), ftb = td.closest("table.glyphs");
      fbox.className = "gp-std";
      [["phase 1", cv.dataset.inverse === "1"], ["phase 2", cv.dataset.inverse !== "1"]].forEach(function (ph) {
        var hostF = document.createElement("span"), c4 = document.createElement("canvas");
        ["width", "height", "colorHi", "colorLo", "dotHi", "dotLo", "palette"].forEach(function (k) { if (ftb && ftb.dataset[k] !== undefined) hostF.dataset[k] = ftb.dataset[k]; });
        c4.dataset.b = cv.dataset.b; if (cv.dataset.color) c4.dataset.color = cv.dataset.color; if (ph[1]) c4.dataset.inverse = "1";
        hostF.appendChild(c4); pop.appendChild(hostF); draw(hostF); pop.removeChild(hostF);
        c4.style.width = c4.width * 2 + "px"; c4.style.height = c4.height * 2 + "px";
        var cellF = document.createElement("div"), boxF = document.createElement("div"), lbF = document.createElement("span");
        boxF.className = "gp-std-cv"; boxF.style.height = cv.height * 2 + "px"; boxF.appendChild(c4);
        lbF.textContent = ph[0]; cellF.appendChild(boxF); cellF.appendChild(lbF); fbox.appendChild(cellF);
      });
      pf(dl, "Glyph (flashing)", fbox);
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
    if (data.ntyp) pf(dl, "Typed as", "not typable");          // A62: a secondary code that no key gives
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
  function cpopOpen(td) {      // popup of a cell of the card codes (A59): the characters punched with the value, with their sources
    var data;
    try { data = JSON.parse(td.dataset.cpop); } catch (e) { return; }
    popClose();
    var host = td.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div");
    var h = document.createElement("p"); h.className = "gp-title"; h.textContent = "Card value " + data.v + " ";
    var sm = document.createElement("small"); sm.textContent = "$" + ("0" + data.v.toString(16).toUpperCase()).slice(-2); h.appendChild(sm);
    tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
    data.items.forEach(function (x) {
      var dl = document.createElement("dl");
      pf(dl, "Character", x.ch + (x.name ? " " + x.name : ""));
      if (x.p) pf(dl, "Punches", x.p);
      if (x.cc !== undefined) pf(dl, "Software code", x.cc + " ($" + ("0" + x.cc.toString(16).toUpperCase()).slice(-2) + ")");
      if (x.bc) pf(dl, "BCD memory code", x.bc + " (octal)");
      if (x.n) pf(dl, "Note", x.n);
      if (x.src && x.src.length) pf(dl, "Sources", srcSpan(x.src));
      pop.appendChild(dl);
    });
    host.appendChild(pop);
    var r = td.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.right + 6, window.innerWidth - pr.width - 8), y = Math.min(Math.max(8, r.top), window.innerHeight - pr.height - 8);
    if (x < 8 || r.right + 6 + pr.width > window.innerWidth) x = Math.max(8, r.left - pr.width - 6);
    pop.style.left = x + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll("table.cardgrid td[data-cpop]").forEach(function (td) {
    td.addEventListener("click", function (e) { e.stopPropagation(); popToggle(td, cpopOpen); });
    td.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); popToggle(td, cpopOpen); } });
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
    if (data.d) { var df = document.createElement("p"); df.className = "gp-sub"; df.textContent = "Differs from the base keyboard"; tt.appendChild(df); }
    hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    function evm(e, f) { var m = document.createElement("span"); m.className = "evm" + (f ? " evm-v" : ""); m.textContent = e; return m; }
    (data.hw || []).forEach(function (h) {          // the hardware lines come first (rule A63)
      var dt = document.createElement("dt"), dd = document.createElement("dd");
      dt.textContent = h.t; dd.textContent = h.v;
      if (h.e) { dd.appendChild(document.createTextNode(" ")); dd.appendChild(evm(h.e, h.f)); }
      if (h.src && h.src.length) { dd.appendChild(document.createTextNode(" ")); dd.appendChild(srcSpan(h.src)); }
      dl.appendChild(dt); dl.appendChild(dd);
    });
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
        if (v.e) { line.appendChild(document.createTextNode(" ")); line.appendChild(evm(v.e, v.f)); }
        if (v.src && v.src.length) { line.appendChild(document.createTextNode(" ")); line.appendChild(srcSpan(v.src)); }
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
  // ---------------------------------------------------------------- token popup (rule A64)
  function tpopOpen(td) {
    var data;
    try { data = JSON.parse(td.dataset.tpop); } catch (e) { return; }
    popClose();
    var table = td.closest("table.tokgrid"), rootp = table ? (table.dataset.root || "") : "";
    var host = td.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div"), h = document.createElement("p"); h.className = "gp-title";
    h.textContent = "Token $" + ("0" + data.c.toString(16).toUpperCase()).slice(-2) + " ";
    var sm = document.createElement("small"); sm.textContent = String(data.c) + (data.u.length > 1 ? " · " + data.u.length + " uses" : ""); h.appendChild(sm);
    tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
    function evm(e, f) { var m = document.createElement("span"); m.className = "evm" + (f ? " evm-v" : ""); m.textContent = e; return m; }
    var dl = document.createElement("dl");
    function row(label, node) { var dt = document.createElement("dt"), dd = document.createElement("dd"); dt.textContent = label; dd.appendChild(node); dl.appendChild(dt); dl.appendChild(dd); return dd; }
    data.u.forEach(function (u) {
      var box = document.createElement("span"), b;
      if (u.url || u.panel) { b = document.createElement("a"); b.href = u.url ? rootp + u.url : "#keywords"; if (!u.url) b.setAttribute("data-panel", ""); }
      else { b = document.createElement("b"); }
      b.textContent = u.k; box.appendChild(b);
      if (u.x) box.appendChild(document.createTextNode(" — " + u.x));
      if (u.ni) { var tg = document.createElement("span"); tg.className = "tag unimpl"; tg.textContent = "not implemented"; box.appendChild(document.createTextNode(" ")); box.appendChild(tg); }
      if (u.e) { box.appendChild(document.createTextNode(" ")); box.appendChild(evm(u.e, u.f)); }
      if (u.src && u.src.length) { box.appendChild(document.createTextNode(" ")); box.appendChild(srcSpan(u.src)); }
      row("Keyword", box);
      if (u.n) row("Notes", document.createTextNode(u.n));
      if (u.o) row("Also", document.createTextNode("the keyword " + u.k + " is also " + u.o.join(", ")));
    });
    (data.i || []).forEach(function (i) {
      var box = document.createElement("span"), b = document.createElement("i"); b.textContent = i.name; box.appendChild(b);
      var t = [i.role, i.payload ? "followed by " + i.payload : null].filter(Boolean).join(", ");
      if (t) box.appendChild(document.createTextNode(" — " + t));
      if (i.e) { box.appendChild(document.createTextNode(" ")); box.appendChild(evm(i.e, i.f)); }
      if (i.src && i.src.length) { box.appendChild(document.createTextNode(" ")); box.appendChild(srcSpan(i.src)); }
      row("Internal", box);
      if (i.n) row("Notes", document.createTextNode(i.n));
    });
    pop.appendChild(dl); host.appendChild(pop);
    var r = td.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.right + 6, window.innerWidth - pr.width - 8), y = Math.min(Math.max(8, r.top), window.innerHeight - pr.height - 8);
    if (x < 8 || r.right + 6 + pr.width > window.innerWidth) x = Math.max(8, r.left - pr.width - 6);
    pop.style.left = x + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll("table.tokgrid td[data-tpop]").forEach(function (td) {
    td.addEventListener("click", function (e) { if (e.target.closest("a")) return; e.stopPropagation(); popToggle(td, tpopOpen); });
    td.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); popToggle(td, tpopOpen); } });
  });
  // ---------------------------------------------------------------- keyword popup (rule A69)
  function kwpopOpen(tr) {
    var data;
    try { data = JSON.parse(tr.dataset.kwpop); } catch (e) { return; }
    popClose();
    var table = tr.closest("table"), rootp = table ? (table.dataset.root || "") : "";
    var host = tr.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div"), h = document.createElement("p"); h.className = "gp-title";
    h.textContent = data.k + " ";
    if (data.e) { var m = document.createElement("span"); m.className = "evm" + (data.f ? " evm-v" : ""); m.textContent = data.e; h.appendChild(m); }
    tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.ni) pf(dl, "State", "not implemented: the interpreter recognizes the token but the command does nothing useful");
    if (data.t) pf(dl, data.t.length > 1 ? "Tokens" : "Token", data.t.join(", "));
    if (data.ab) pf(dl, "Abbreviation", data.ab.join(", "));
    if (data.l) pf(dl, "Layer", data.l);
    (data.al || []).forEach(function (a) { pf(dl, "Also", a); });
    (data.u || []).forEach(function (u) {
      var box = document.createElement("span");
      if (u.u) { var a = document.createElement("a"); a.href = rootp + u.u; a.textContent = u.n; box.appendChild(a); } else { box.appendChild(document.createTextNode(u.n)); }
      if (u.r) box.appendChild(document.createTextNode(" (" + u.r + ")"));
      pf(dl, "Used in", box);
    });
    if (data.n) pf(dl, "Notes", data.n);
    if (data.src && data.src.length) pf(dl, "Source", srcSpan(data.src));
    else pf(dl, "Source", "none recorded");
    pop.appendChild(dl); host.appendChild(pop);
    var r = tr.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.left + 40, window.innerWidth - pr.width - 8), y = Math.min(r.bottom + 4, window.innerHeight - pr.height - 8);
    if (y < 8) y = 8;
    pop.style.left = Math.max(8, x) + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll("table.keywords tr.kwrow[data-kwpop]").forEach(function (tr) {
    tr.addEventListener("click", function (e) { if (e.target.closest("a")) return; e.stopPropagation(); popToggle(tr, kwpopOpen); });
    tr.addEventListener("keydown", function (e) { if (e.target === tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); popToggle(tr, kwpopOpen); } });
  });
  // ---------------------------------------------------------------- operator popup (rule A70)
  function oppopOpen(tr) {
    var data;
    try { data = JSON.parse(tr.dataset.oppop); } catch (e) { return; }
    popClose();
    var host = tr.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    function evm(e, f) { var m = document.createElement("span"); m.className = "evm" + (f ? " evm-v" : ""); m.textContent = e; return m; }
    data.forEach(function (o) {
      var hd = document.createElement("div"); hd.className = "gp-head";
      var tt = document.createElement("div"), h = document.createElement("p"); h.className = "gp-title";
      h.textContent = o.o + (o.t ? " " + o.t.toLowerCase() : "") + " ";
      if (o.e) h.appendChild(evm(o.e, o.f));
      tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
      var dl = document.createElement("dl");
      if (o.p !== undefined) pf(dl, "Precedence", String(o.p));
      pf(dl, "Associativity", o.a);
      pf(dl, "Source", o.src && o.src.length ? srcSpan(o.src) : "none recorded");
      pop.appendChild(dl);
    });
    host.appendChild(pop);
    var r = tr.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.left + 40, window.innerWidth - pr.width - 8), y = Math.min(r.bottom + 4, window.innerHeight - pr.height - 8);
    if (y < 8) y = 8;
    pop.style.left = Math.max(8, x) + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll("table.operators tr.oprow[data-oppop]").forEach(function (tr) {
    tr.addEventListener("click", function (e) { if (e.target.closest("a")) return; e.stopPropagation(); popToggle(tr, oppopOpen); });
    tr.addEventListener("keydown", function (e) { if (e.target === tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); popToggle(tr, oppopOpen); } });
  });
  // ---------------------------------------------------------------- data type popup (rule A71)
  function dtpopOpen(tr) {
    var data;
    try { data = JSON.parse(tr.dataset.dtpop); } catch (e) { return; }
    popClose();
    var host = tr.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    function evm(e, f) { var m = document.createElement("span"); m.className = "evm" + (f ? " evm-v" : ""); m.textContent = e; return m; }
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div"), h = document.createElement("p"); h.className = "gp-title";
    h.textContent = data.n + " ";
    if (data.e) h.appendChild(evm(data.e, data.f));
    tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.sz) pf(dl, "Size", data.sz);
    if (data.rg) pf(dl, "Range", data.rg);
    if (data.ma) pf(dl, "Mantissa", data.ma);
    if (data.ex) pf(dl, "Exponent", data.ex);
    if (data.fm) pf(dl, "Format", data.fm);
    if (data.sg) { var sb = document.createElement("span"); sb.appendChild(document.createTextNode(data.sg + " ")); if (data.sge) sb.appendChild(evm(data.sge, 0)); pf(dl, "Signed", sb); }
    if (data.vu) pf(dl, "Variables", data.vu);
    if (data.nt) pf(dl, "Notes", data.nt);
    pf(dl, "Source", data.src && data.src.length ? srcSpan(data.src) : "none recorded");
    pop.appendChild(dl); host.appendChild(pop);
    var r = tr.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.left + 40, window.innerWidth - pr.width - 8), y = Math.min(r.bottom + 4, window.innerHeight - pr.height - 8);
    if (y < 8) y = 8;
    pop.style.left = Math.max(8, x) + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll("table.datatypes tr.dtrow[data-dtpop]").forEach(function (tr) {
    tr.addEventListener("click", function (e) { if (e.target.closest("a")) return; e.stopPropagation(); popToggle(tr, dtpopOpen); });
    tr.addEventListener("keydown", function (e) { if (e.target === tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); popToggle(tr, dtpopOpen); } });
  });
  // ---------------------------------------------------------------- error popup (rule A72)
  function erpopOpen(tr) {
    var data;
    try { data = JSON.parse(tr.dataset.erpop); } catch (e) { return; }
    popClose();
    var table = tr.closest("table"), rootp = table ? (table.dataset.root || "") : "";
    var host = tr.closest("dialog") || document.body;
    pop = document.createElement("div"); pop.className = "gpop";
    function evm(e, f) { var m = document.createElement("span"); m.className = "evm" + (f ? " evm-v" : ""); m.textContent = e; return m; }
    var hd = document.createElement("div"); hd.className = "gp-head";
    var tt = document.createElement("div"), h = document.createElement("p"); h.className = "gp-title";
    h.textContent = data.n + " ";
    if (data.e) h.appendChild(evm(data.e, data.f));
    tt.appendChild(h); hd.appendChild(tt); pop.appendChild(hd);
    var dl = document.createElement("dl");
    if (data.no !== undefined) pf(dl, "Number", String(data.no));
    if (data.d) pf(dl, "Meaning", data.d);
    pf(dl, "Source", data.src && data.src.length ? srcSpan(data.src) : "none recorded");
    if (data.rb && data.rb.length) {
      var box = document.createElement("span");
      data.rb.forEach(function (r) {
        var p = document.createElement("p"); p.className = "gp-rb";
        var a = document.createElement("a"); a.href = rootp + r.u; a.textContent = r.n; p.appendChild(a);
        if (r.e) { p.appendChild(document.createTextNode(" ")); p.appendChild(evm(r.e, 0)); }
        if (r.c) { p.appendChild(document.createElement("br")); p.appendChild(document.createTextNode(r.c)); }
        box.appendChild(p);
      });
      if (data.more) { var mo = document.createElement("p"); mo.className = "gp-rb gap"; mo.textContent = "and " + data.more + " more (see the column Raised by)"; box.appendChild(mo); }
      pf(dl, "Raised by", box);
    }
    pop.appendChild(dl); host.appendChild(pop);
    var r = tr.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    var x = Math.min(r.left + 40, window.innerWidth - pr.width - 8), y = Math.min(r.bottom + 4, window.innerHeight - pr.height - 8);
    if (y < 8) y = 8;
    pop.style.left = Math.max(8, x) + "px"; pop.style.top = y + "px";
  }
  document.querySelectorAll("table.errors tr.errow[data-erpop]").forEach(function (tr) {
    tr.addEventListener("click", function (e) { if (e.target.closest("a, summary, details")) return; e.stopPropagation(); popToggle(tr, erpopOpen); });
    tr.addEventListener("keydown", function (e) { if (e.target === tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); popToggle(tr, erpopOpen); } });
  });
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
  document.querySelectorAll(".kbset").forEach(function (set) {          // several keyboards of one machine: one button each
    var btns = set.querySelectorAll(".kb-btn");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        btns.forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
        set.querySelectorAll(".kbunit").forEach(function (u) { u.hidden = u.dataset.kb !== b.dataset.kb; });
        popClose();
      });
    });
  });
  document.addEventListener("click", function (e) { if (pop && !pop.contains(e.target)) popClose(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") popClose(); });
})();
