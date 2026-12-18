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
  // index; the cell is as wide as the dot bits. data-limit = number of rows to draw (NTSC shows 8 of 9).
  function draw(t) {
    var w = +t.dataset.width, h = +t.dataset.height;
    var rb = t.dataset.colorHi !== undefined, dotHi, dotLo, cHi, cLo, pal;
    if (rb) {
      dotHi = +t.dataset.dotHi; dotLo = +t.dataset.dotLo; cHi = +t.dataset.colorHi; cLo = +t.dataset.colorLo;
      try { pal = JSON.parse(t.dataset.palette); } catch (e) { rb = false; }
    }
    var rowBytes = Math.ceil(w / 8);
    if (rb) w = Math.min(w, dotHi - dotLo + 1);
    var shown = t.dataset.limit ? Math.min(h, +t.dataset.limit) : h;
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

  // options of a character table: only the glyphs that differ from the base set, NTSC rows, palette
  function table(id) { return document.getElementById(id); }
  document.querySelectorAll("input[data-only-diff]").forEach(function (box) {
    box.addEventListener("change", function () { table(box.dataset.onlyDiff).classList.toggle("only-diff", box.checked); });
  });
  document.querySelectorAll("input[data-limit-rows]").forEach(function (box) {
    box.addEventListener("change", function () {
      var t = table(box.dataset.limitRows);
      if (box.checked) t.dataset.limit = box.dataset.rows; else delete t.dataset.limit;
      draw(t);
    });
  });
  document.querySelectorAll("select[data-palette-for]").forEach(function (sel) {
    sel.addEventListener("change", function () {
      var id = sel.dataset.paletteFor, t = table(id), opt = sel.options[sel.selectedIndex];
      t.dataset.palette = opt.dataset.rgb;
      draw(t);
      document.querySelectorAll('div[data-legend-for="' + id + '"]').forEach(function (d) {
        d.hidden = d.dataset.paletteId !== sel.value;
      });
    });
  });
})();
