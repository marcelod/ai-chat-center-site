// Small extras for the AI Chat Center site. The pages work fully without this file.
(function () {
  'use strict';

  var lang = document.documentElement.lang || 'en';
  var pt = lang.toLowerCase().indexOf('pt') === 0;
  var label = { copy: pt ? 'Copiar' : 'Copy', copied: pt ? 'Copiado' : 'Copied', failed: pt ? 'Selecione e copie' : 'Select and copy' };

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

  // Clips: play while in view, only when motion is welcome; otherwise keep the player controls.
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
    if (!reduce) video.removeAttribute('controls');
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
