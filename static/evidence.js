/* Reliability marks (rule A48): a click on a mark opens its definition and a link to the explanation page. */
(function () {
  var pop = null, owner = null;
  function close() { if (pop) { pop.remove(); pop = null; owner = null; } }
  function open(el) {
    var d = (window.EVIDENCE || {})[el.getAttribute("data-ev")];
    if (!d) return;
    if (owner === el) { close(); return; }
    close();
    pop = document.createElement("div"); pop.className = "gpop evpop"; pop.setAttribute("role", "dialog");
    var h = document.createElement("b"); h.textContent = d[0] + ". "; pop.appendChild(h);
    pop.appendChild(document.createTextNode(d[1]));
    var p = document.createElement("p"), a = document.createElement("a");
    a.href = (document.body.getAttribute("data-root") || "") + "reliability.html";
    a.textContent = "How to read the reliability of the data"; p.appendChild(a); pop.appendChild(p);
    document.body.appendChild(pop);
    var r = el.getBoundingClientRect();
    pop.style.left = Math.max(8, Math.min(r.left, window.innerWidth - pop.offsetWidth - 8)) + "px";
    pop.style.top = Math.min(r.bottom + 4, window.innerHeight - pop.offsetHeight - 8) + "px";
    owner = el;
  }
  function mark(t) { return t && t.closest ? t.closest("[data-ev]") : null; }
  document.addEventListener("click", function (e) {
    var m = mark(e.target);
    if (m && !m.closest(".gpop")) { e.stopPropagation(); e.preventDefault(); open(m); }
    else if (pop && !e.target.closest(".evpop")) close();
  }, true);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") close();
    else if ((e.key === "Enter" || e.key === " ") && mark(e.target)) { e.preventDefault(); open(mark(e.target)); }
  });
})();
