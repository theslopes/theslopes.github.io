(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const base = document.body.dataset.base;
  const key = 'slope-play:favorites';
  let memory = [];
  const getFavorites = () => {
    try { const parsed = JSON.parse(localStorage.getItem(key) || '[]'); return Array.isArray(parsed) ? parsed.filter(x => typeof x === 'string') : []; }
    catch { return memory; }
  };
  function saveFavorites(items) {
    memory = items;
    try { localStorage.setItem(key, JSON.stringify(items)); } catch { /* session-only fallback */ }
  }
  let toastTimer;
  function notify(message) {
    const el = $('toast'); el.textContent = message; el.classList.add('visible');
    clearTimeout(toastTimer); toastTimer = setTimeout(() => el.classList.remove('visible'), 3000);
  }
  const game = $('game-frame');
  const stage = $('player-stage');
  // Fixed-size embeds must be rendered at their true native dimensions.
  // Scaling the entire document avoids blank side strips and does not crop controls.
  function fitNativeGame() {
    if (!game || !stage) return;
    const width = Number(stage.dataset.nativeWidth);
    const height = Number(stage.dataset.nativeHeight);
    if (!(width > 0 && height > 0)) return;
    const availableWidth = stage.clientWidth;
    const availableHeight = stage.clientHeight;
    if (!availableWidth || !availableHeight) return;
    const scale = Math.min(availableWidth / width, availableHeight / height);
    const x = (availableWidth - width * scale) / 2;
    const y = (availableHeight - height * scale) / 2;
    Object.assign(game.style, {
      width: width + 'px',
      height: height + 'px',
      left: '0',
      top: '0',
      right: 'auto',
      bottom: 'auto',
      transformOrigin: 'top left',
      transform: 'translate(' + x + 'px,' + y + 'px) scale(' + scale + ')'
    });
  }
  if (game && stage) {
    fitNativeGame();
    game.addEventListener('load', fitNativeGame);
    if ('ResizeObserver' in window) {
      const observer = new ResizeObserver(fitNativeGame);
      observer.observe(stage);
    } else {
      window.addEventListener('resize', fitNativeGame);
    }
    document.addEventListener('fullscreenchange', () => requestAnimationFrame(fitNativeGame));
  }
  $('reload-game')?.addEventListener('click', () => { game.src = game.src; notify('Reloading game…'); });
  $('fullscreen-game')?.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else if (document.querySelector('.player-card').requestFullscreen) await document.querySelector('.player-card').requestFullscreen();
      else notify('Fullscreen is not supported on this device.');
    } catch { notify('Fullscreen is unavailable in this browser.'); }
  });
  document.addEventListener('fullscreenchange', () => {
    $('fullscreen-game')?.setAttribute('aria-pressed', String(Boolean(document.fullscreenElement)));
  });
  $('share-game')?.addEventListener('click', async () => {
    try {
      if (navigator.share) await navigator.share({title: document.title, url: location.href});
      else if (navigator.clipboard) { await navigator.clipboard.writeText(location.href); notify('Game link copied.'); }
      else notify('Copy the game address from your browser.');
    } catch (err) { if (err.name !== 'AbortError') notify('Copy the game address from your browser.'); }
  });
  const favorite = $('favorite-game');
  function updateFavorite() {
    if (!favorite) return;
    const active = getFavorites().includes(favorite.dataset.slug);
    favorite.setAttribute('aria-pressed', String(active));
    favorite.setAttribute('aria-label', active ? 'Remove from favorites' : 'Save to favorites');
    favorite.firstElementChild.textContent = active ? '♥' : '♡';
  }
  favorite?.addEventListener('click', () => {
    const slug = favorite.dataset.slug;
    const items = getFavorites(), active = items.includes(slug);
    saveFavorites(active ? items.filter(x => x !== slug) : [...items, slug]);
    updateFavorite(); notify(active ? 'Removed from favorites.' : 'Saved to favorites.');
  });
  updateFavorite();
  const dialog = $('game-dialog'), input = $('game-search'), results = $('dialog-results');
  let catalogPromise, mode = 'search', run = 0;
  const catalog = () => catalogPromise ||= fetch(base + 'game-catalog.json').then(r => {
    if (!r.ok) throw Error('Catalog unavailable'); return r.json();
  }).catch(err => { catalogPromise = undefined; throw err; });
  async function render() {
    const revision = ++run;
    results.textContent = 'Loading games…';
    try {
      let records = await catalog();
      if (revision !== run) return;
      if (mode === 'favorites') records = records.filter(g => getFavorites().includes(g.slug));
      else records = records.filter(g => g.name.toLowerCase().includes(input.value.trim().toLowerCase()));
      results.replaceChildren();
      if (!records.length) { results.textContent = mode === 'favorites' ? 'No favorites saved yet.' : 'No matching games.'; return; }
      records.forEach(g => {
        const a = document.createElement('a'); a.className = 'result-link'; a.href = g.path; a.textContent = g.name; results.append(a);
      });
    } catch { if (revision === run) results.textContent = 'Unable to load games. Please use All games.'; }
  }
  function openDialog(nextMode) {
    mode = nextMode;
    $('dialog-heading').textContent = mode === 'favorites' ? 'Favorite games' : 'Find a game';
    input.hidden = mode === 'favorites'; input.value = '';
    if (!dialog.open) dialog.showModal();
    if (mode === 'search') input.focus();
    render();
  }
  $('search-open')?.addEventListener('click', () => openDialog('search'));
  $('favorites-open')?.addEventListener('click', () => openDialog('favorites'));
  $('dialog-close')?.addEventListener('click', () => dialog.close());
  input?.addEventListener('input', render);
  dialog?.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
  document.addEventListener('keydown', e => {
    if (e.key === '/' && !dialog.open && !/^(INPUT|TEXTAREA)$/.test(e.target.tagName) && !e.target.isContentEditable) { e.preventDefault(); openDialog('search'); }
  });
})();
