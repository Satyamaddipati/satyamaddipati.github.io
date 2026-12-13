/* Progressive enhancement: navigation works with JavaScript disabled. */
(() => {
  const header = document.querySelector('.site-header');
  const button = document.querySelector('.menu-toggle');
  const nav = document.getElementById('main-nav');
  if (header && button && nav) {
    function closeMenu(returnFocus = false) {
      header.classList.remove('menu-open');
      button.setAttribute('aria-expanded', 'false');
      if (returnFocus) button.focus();
    }
    button.hidden = false;
    header.classList.add('menu-ready');
    button.addEventListener('click', () => {
      const open = button.getAttribute('aria-expanded') !== 'true';
      button.setAttribute('aria-expanded', String(open));
      header.classList.toggle('menu-open', open);
    });
    nav.addEventListener('click', event => {
      const link = event.target.closest('a');
      if (!link) return;
      closeMenu();
      // Keep keyboard focus at the destination after closing a same-page menu.
      if (link.hash && link.pathname === window.location.pathname) {
        const target = document.getElementById(link.hash.slice(1));
        if (target) {
          target.setAttribute('tabindex', '-1');
          target.focus({ preventScroll: true });
        }
      }
    });
    header.addEventListener('keydown', event => {
      if (event.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') closeMenu(true);
    });
    document.addEventListener('click', event => {
      if (!header.contains(event.target)) closeMenu();
    });
    window.matchMedia('(min-width: 721px)').addEventListener('change', () => closeMenu());
  }
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
  // Dormant: /about/ no longer renders #life-lately (see docs/snippets/life-lately.html).
  // The module loads only if that section is restored.
  const lately = document.getElementById('life-lately');
  if (lately) {
    import('/assets/js/live/life-lately.js')
      .then(({ initLifeLately }) => initLifeLately(lately))
      .catch(() => {});
  }
})();

// Keep the color preference local. The head restores it before the first paint.
(() => {
  const toggle = document.getElementById('theme-toggle');
  if (!toggle) return;
  const root = document.documentElement;
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  let manual = false;
  try { manual = !!localStorage.getItem('portfolio-theme'); } catch {}
  function apply(dark) {
    root.dataset.theme = dark ? 'dark' : 'light';
    toggle.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    document.querySelector('meta[name="theme-color"]').content = getComputedStyle(root).getPropertyValue('--paper').trim();
  }
  apply(manual ? root.dataset.theme === 'dark' : system.matches);
  toggle.hidden = false;
  toggle.addEventListener('click', () => {
    manual = true;
    apply(root.dataset.theme !== 'dark');
    try { localStorage.setItem('portfolio-theme', root.dataset.theme); } catch {}
  });
  system.addEventListener('change', event => { if (!manual) apply(event.matches); });
})();

(() => {
  const viewer = document.getElementById('photo-viewer');
  if (!viewer) return;
  const clocks = Array.from(document.querySelectorAll('time[data-zone]'), element => ({
    element,
    format: new Intl.DateTimeFormat('en-US', {
      timeZone: element.dataset.zone, hour: 'numeric', minute: '2-digit'
    })
  }));
  function tick() {
    const now = new Date();
    for (const { element, format } of clocks) {
      element.dateTime = now.toISOString();
      element.textContent = format.format(now);
    }
    setTimeout(tick, 60000 - Date.now() % 60000);
  }
  tick();

  // Without dialog support the links open the original photographs.
  if (!viewer.showModal) return;
  const photos = [...document.querySelectorAll('.prints a')];
  let current = 0;
  function show(index) {
    current = (index + photos.length) % photos.length;
    const photo = photos[current];
    viewer.querySelector('#photo-name').textContent = photo.dataset.caption;
    const image = photo.querySelector('img').cloneNode();
    image.src = photo.href;
    viewer.querySelector('#photo-frame').replaceChildren(image);
    viewer.querySelector('#photo-credit').textContent = photo.dataset.credit;
  }
  photos.forEach((photo, index) => {
    photo.setAttribute('aria-haspopup', 'dialog');
    photo.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      show(index);
      viewer.showModal();
    });
  });
  viewer.querySelectorAll('[data-step]').forEach(button => {
    button.addEventListener('click', () => show(current + Number(button.dataset.step)));
  });
  viewer.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') show(current - 1);
    if (event.key === 'ArrowRight') show(current + 1);
  });
  viewer.addEventListener('click', event => {
    if (event.target === viewer) viewer.close();
  });
})();
