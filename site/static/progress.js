(function () {
  var tabs = document.getElementById("ptabs");
  var views = {"#missing": document.getElementById("missing"), "#done": document.getElementById("done")};
  if (!tabs || !views["#missing"] || !views["#done"]) return;
  function show(h) {
    if (!views[h]) h = "#missing";
    Object.keys(views).forEach(function (k) { views[k].hidden = k !== h; });
    Array.prototype.forEach.call(tabs.querySelectorAll("a"), function (a) {
      a.setAttribute("aria-current", a.getAttribute("href") === h ? "true" : "false");
    });
  }
  tabs.addEventListener("click", function (ev) {
    var a = ev.target.closest("a");
    if (!a) return;
    ev.preventDefault();
    show(a.getAttribute("href"));
  });
  show(location.hash === "#done" ? "#done" : "#missing");
})();
