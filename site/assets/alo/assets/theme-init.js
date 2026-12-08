// Ālo Labs theme init. Load it in <head>, before the stylesheets, so the theme applies before first paint.
// Light is the default whatever the system prefers; dark applies only when the visitor chose it.
// The storage key comes from <html data-theme-key="…"> (PROJECT: set it to "<project>-theme"), default "alo-theme".
(function () {
  var root = document.documentElement;
  var key = (root.dataset && root.dataset.themeKey) || 'alo-theme';
  var theme = null;
  try { theme = localStorage.getItem(key); } catch (error) { /* storage unavailable */ }
  if (theme !== 'light' && theme !== 'dark') theme = 'light';
  root.dataset.theme = theme;
  root.classList.add('js');
})();
