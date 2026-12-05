/* Theme and mode of the site: attributes data-theme and data-mode on <html>, read by static/style.css.
   Choices are kept in localStorage (may be unavailable: then the default applies). */
(function () {
  var root = document.documentElement;
  var THEMES = ["amber", "red", "green"], MODES = ["auto", "light", "dark"];
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function get(k, d) { try { return window.localStorage.getItem(k) || d; } catch (e) { return d; } }
  function set(k, v) { try { window.localStorage.setItem(k, v); } catch (e) {} }
  function apply() {
    var t = get("b2b-theme", "amber"), m = get("b2b-mode", "auto");
    if (THEMES.indexOf(t) < 0) t = "amber";
    if (MODES.indexOf(m) < 0) m = "auto";
    root.setAttribute("data-theme", t);
    root.setAttribute("data-mode", m === "auto" ? (mq && mq.matches ? "dark" : "light") : m);
    return [t, m];
  }
  apply();
  if (mq && mq.addEventListener) mq.addEventListener("change", apply);
  document.addEventListener("DOMContentLoaded", function () {
    var cur = apply();
    [["theme-select", "b2b-theme", cur[0]], ["mode-select", "b2b-mode", cur[1]]].forEach(function (x) {
      var el = document.getElementById(x[0]);
      if (!el) return;
      el.value = x[2];
      el.addEventListener("change", function () { set(x[1], el.value); apply(); });
    });
  });
})();
