// Collapsible sections: open the ones that contain the target of a link, Expand all / Collapse all.
(function () {
  "use strict";
  function openFor(el) {
    for (var n = el; n; n = n.parentElement) if (n.tagName === "DETAILS") n.open = true;
  }
  function showHash() {
    var id = decodeURIComponent(location.hash.replace(/^#/, ""));
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    // an empty anchor opens the section that follows it
    var target = el.tagName === "DETAILS" || el.childNodes.length ? el : (el.nextElementSibling || el);
    openFor(target);
    target.scrollIntoView({ block: "start" });
  }
  document.querySelectorAll("[data-expand]").forEach(function (b) {
    b.addEventListener("click", function () {
      var all = b.dataset.expand === "all";
      document.querySelectorAll("details").forEach(function (d) {
        d.open = all || d.hasAttribute("data-keep-open");
      });
    });
  });
  window.addEventListener("hashchange", showHash);
  showHash();
})();
