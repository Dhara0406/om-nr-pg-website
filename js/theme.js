// Dark / light mode. Loaded in <head> (not deferred) so the page never flashes the wrong theme.
// The choice is kept only in the visitor's own browser (localStorage); nothing is sent anywhere.
(function () {
  var KEY = "omnrpg-theme";
  var root = document.documentElement;

  function saved() {
    try { return localStorage.getItem(KEY); } catch (err) { return null; }
  }
  function save(theme) {
    try { localStorage.setItem(KEY, theme); } catch (err) { /* private mode: just don't remember */ }
  }
  function deviceTheme() {
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function updateButton(button, theme) {
    button.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    button.setAttribute("aria-label", theme === "dark" ? "Switch to light mode" : "Switch to dark mode");
  }

  var stored = saved();
  root.dataset.theme = stored === "dark" || stored === "light" ? stored : deviceTheme();

  function init() {
    var button = document.getElementById("theme-toggle");
    if (!button) return;
    updateButton(button, root.dataset.theme);
    button.addEventListener("click", function () {
      var next = root.dataset.theme === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      save(next);
      updateButton(button, next);
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
