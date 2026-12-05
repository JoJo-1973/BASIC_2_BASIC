// Actions page: dialect and category filters, collapsible groups, link to a single action.
(function () {
  "use strict";
  var selD = document.getElementById("filter-dialect");
  var selG = document.getElementById("filter-group");
  var table = document.getElementById("matrix");
  var count = document.getElementById("count");
  var KEY = "b2b-action-filters";
  var groups = Array.prototype.slice.call(table.querySelectorAll("tbody.grp"));

  function setOpen(tb, open) {
    tb.classList.toggle("open", open);
    var b = tb.querySelector(".gtoggle");
    if (b) b.setAttribute("aria-expanded", open ? "true" : "false");
  }

  function apply(fromCategory) {
    var d = selD.value, g = selG.value, visible = 0;
    groups.forEach(function (tb) {
      var rows = 0;
      var groupOk = !g || tb.dataset.group === g;
      tb.querySelectorAll("tr.action-row").forEach(function (tr) {
        var ok = groupOk && (!d || tr.dataset.dialects.indexOf(" " + d + " ") >= 0);
        tr.hidden = !ok;
        if (ok) rows++;
      });
      tb.hidden = !rows;
      var c = tb.querySelector(".gcount");
      if (c) c.textContent = "(" + rows + ")";
      if (fromCategory === true && g && tb.dataset.group === g && rows) setOpen(tb, true);
      visible += rows;
    });
    // with a dialect selected only its column is shown
    table.querySelectorAll("[data-dialect]").forEach(function (c) {
      c.hidden = !!d && c.dataset.dialect !== d;
    });
    table.querySelectorAll("tr.group th").forEach(function (th) {
      th.colSpan = d ? 2 : table.tHead.rows[0].cells.length;
    });
    count.textContent = visible + (visible === 1 ? " action" : " actions");
    try { sessionStorage.setItem(KEY, JSON.stringify({ d: d, g: g })); } catch (e) {}
  }

  function showHash() {
    var id = decodeURIComponent(location.hash.replace(/^#/, ""));
    if (!id) return;
    var tr = document.getElementById(id);
    if (!tr || !tr.classList.contains("action-row")) return;
    // a filter that hides the row is cleared
    if (tr.hidden || tr.parentNode.hidden) { selD.value = ""; selG.value = ""; apply(false); }
    setOpen(tr.parentNode, true);
    table.querySelectorAll("tr.hl").forEach(function (x) { x.classList.remove("hl"); });
    tr.classList.add("hl");
    tr.scrollIntoView({ block: "center" });
  }

  groups.forEach(function (tb) {
    var b = tb.querySelector(".gtoggle");
    if (b) b.addEventListener("click", function () { setOpen(tb, !tb.classList.contains("open")); });
  });
  document.getElementById("expand-all").addEventListener("click", function () {
    groups.forEach(function (tb) { if (!tb.hidden) setOpen(tb, true); });
  });
  document.getElementById("collapse-all").addEventListener("click", function () {
    groups.forEach(function (tb) { setOpen(tb, false); });
  });

  // restore the filters, unless arriving to see a specific action
  try {
    var s = JSON.parse(sessionStorage.getItem(KEY) || "null");
    if (s && !location.hash) {
      if (selD.querySelector('option[value="' + s.d + '"]')) selD.value = s.d;
      if (selG.querySelector('option[value="' + s.g + '"]')) selG.value = s.g;
    }
  } catch (e) {}

  selD.addEventListener("change", function () { apply(false); });
  selG.addEventListener("change", function () { apply(true); });
  window.addEventListener("hashchange", showHash);
  apply(!!selG.value);
  showHash();
})();
