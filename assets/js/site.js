// Small extras for the AI Chat Center site. The pages work fully without this file.
(function () {
  'use strict';

  var lang = document.documentElement.lang || 'en';
  var pt = lang.toLowerCase().indexOf('pt') === 0;
  var label = { copy: pt ? 'Copiar' : 'Copy', copied: pt ? 'Copiado' : 'Copied', failed: pt ? 'Selecione e copie' : 'Select and copy' };

  // Theme. Until the visitor picks one, the page follows the system (and so does a page without JS). The choice
  // lives in localStorage ('acc-theme'); the inline script in <head> applies it before the first paint. Here:
  // the button, the screenshots (their dark <source> is chosen by a media query, so it is rewritten to follow the
  // chosen theme), and the browser's color-scheme and theme-color.
  var root = document.documentElement;
  var KEY = 'acc-theme';
  var systemDark = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  var PAGE = { light: '#f4f5f7', dark: '#0e1015' };

  function chosen() {
    var t = root.getAttribute('data-theme');
    return t === 'light' || t === 'dark' ? t : null;
  }
  function effective() {
    return chosen() || (systemDark && systemDark.matches ? 'dark' : 'light');
  }
  function applyTheme() {
    var choice = chosen();
    var media = choice === 'dark' ? 'all' : choice === 'light' ? 'not all' : '(prefers-color-scheme: dark)';
    document.querySelectorAll('source[data-theme-dark]').forEach(function (source) {
      if (source.getAttribute('media') !== media) source.setAttribute('media', media);
    });
    var scheme = document.querySelector('meta[name="color-scheme"]');
    if (scheme) scheme.setAttribute('content', choice || 'light dark');
    document.querySelectorAll('meta[name="theme-color"]').forEach(function (meta) {
      var own = (meta.getAttribute('media') || '').indexOf('dark') !== -1 ? 'dark' : 'light';
      meta.setAttribute('content', PAGE[choice || own]);
    });
    if (toggle) toggle.setAttribute('aria-pressed', effective() === 'dark' ? 'true' : 'false');
  }

  var toggle = document.querySelector('.theme-toggle');
  if (toggle) {
    toggle.hidden = false;
    toggle.addEventListener('click', function () {
      var next = effective() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem(KEY, next); } catch (e) { /* private mode: the choice lasts for this page only */ }
      applyTheme();
    });
  }
  if (systemDark && systemDark.addEventListener) systemDark.addEventListener('change', applyTheme);
  applyTheme();

  // Copy buttons on code blocks (added here, so a page without JS shows no dead button).
  if (navigator.clipboard && window.isSecureContext) {
    document.querySelectorAll('.code-block').forEach(function (block) {
      var pre = block.querySelector('pre');
      if (!pre) return;
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'copy';
      button.textContent = label.copy;
      button.setAttribute('aria-label', label.copy + ': ' + (block.getAttribute('data-copy-label') || ''));
      button.addEventListener('click', function () {
        navigator.clipboard.writeText(pre.innerText.trim()).then(
          function () { button.textContent = label.copied; },
          function () { button.textContent = label.failed; }
        );
        setTimeout(function () { button.textContent = label.copy; }, 2000);
      });
      block.appendChild(button);
    });
  }

  // Clips: play while in view, only when motion is welcome. The player controls always stay, so a clip can be paused.
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var videos = Array.prototype.slice.call(document.querySelectorAll('.video video'));

  videos.forEach(function (video) {
    var sources = video.querySelectorAll('source');
    var failed = 0;
    // A clip whose files are not there yet keeps its poster and loses the player that cannot play.
    Array.prototype.forEach.call(sources, function (source) {
      source.addEventListener('error', function () {
        failed += 1;
        if (failed === sources.length) {
          video.removeAttribute('controls');
          video.closest('.video').classList.add('is-missing');
          video.setAttribute('data-missing', '');
        }
      });
    });
  });

  if (reduce || !('IntersectionObserver' in window)) return;

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      var video = entry.target;
      if (video.hasAttribute('data-missing')) return;
      if (entry.isIntersecting) {
        if (video.preload === 'none') {
          video.preload = 'metadata';
          video.load();
        }
        var playing = video.play();
        if (playing && playing.catch) playing.catch(function () { /* missing file or autoplay refused */ });
      } else {
        video.pause();
      }
    });
  }, { threshold: 0.5 });

  videos.forEach(function (video) { observer.observe(video); });
})();
