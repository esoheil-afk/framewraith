// Closes the menu after a choice, a tap outside it, or Escape. It opens without this file.
const menu = document.querySelector('.menu');
if (menu) {
  document.addEventListener('click', e => {
    if (menu.open && (e.target.closest('.panel a') || !menu.contains(e.target))) menu.open = false;
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
  });
}

// A tap on a picture, or Enter on a keyboard, opens it large on top of the page. A second tap shows it in
// full size, and you can move around in it. The X, Escape, Back and a tap next to the picture close it.
const pictures = document.querySelectorAll('.bracket img, img.vm');
if (pictures.length && window.HTMLDialogElement) {
  const viewer = document.createElement('dialog');
  viewer.className = 'viewer';
  const frame = document.createElement('div');
  frame.className = 'viewer-frame';
  const large = document.createElement('img');
  const shut = document.createElement('button');
  shut.type = 'button';
  shut.className = 'viewer-shut';
  shut.setAttribute('aria-label', 'Close the picture');
  shut.textContent = '\u00d7';
  frame.append(large);
  viewer.append(frame, shut);
  document.body.append(viewer);

  const leave = () => { if (history.state && history.state.picture) history.back(); else viewer.close(); };
  // Full size keeps the spot you tapped under your finger.
  const zoom = e => {
    const box = large.getBoundingClientRect();
    const x = e.clientX ? (e.clientX - box.left) / box.width : .5;
    const y = e.clientY ? (e.clientY - box.top) / box.height : .5;
    const full = viewer.classList.toggle('full');
    if (full) {
      frame.scrollLeft = x * large.offsetWidth - frame.clientWidth / 2;
      frame.scrollTop = y * large.offsetHeight - frame.clientHeight / 2;
    }
  };
  frame.addEventListener('click', e => { if (e.target === large) zoom(e); else leave(); });
  shut.addEventListener('click', leave);
  viewer.addEventListener('cancel', e => { e.preventDefault(); leave(); });
  window.addEventListener('popstate', () => { if (viewer.open) viewer.close(); });

  pictures.forEach(img => {
    img.classList.add('big');
    const open = () => {
      large.src = img.currentSrc || img.src;
      large.alt = img.alt;
      viewer.setAttribute('aria-label', img.alt || 'Picture');
      viewer.classList.remove('full');
      history.pushState({ picture: true }, '');
      viewer.showModal();
    };
    img.tabIndex = 0;
    img.setAttribute('role', 'button');
    img.addEventListener('click', open);
    img.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
  });
}

// "Pause animations" at the bottom of a page. It uses the same rules as "reduce motion" in your system's
// settings, and your browser remembers it. Nothing is sent anywhere.
const foot = document.querySelector('footer p');
if (foot && document.querySelector('.scene, .hero, .rise, canvas.north')) {
  const rules = [...document.styleSheets].flatMap(s => [...s.cssRules]).filter(r => r.media && r.media.mediaText.includes('prefers-reduced-motion'));
  const own = rules.map(r => r.media.mediaText);
  const button = document.createElement('button');
  button.type = 'button'; button.className = 'calm';
  const set = still => {
    rules.forEach((r, i) => { r.media.mediaText = still ? (own[i].includes('no-preference') ? 'not all' : 'all') : own[i]; });
    document.documentElement.classList.toggle('still', still);
    button.textContent = still ? 'Play animations' : 'Pause animations';
  };
  let still = false;
  try { still = localStorage.getItem('still') === 'yes'; } catch {}
  set(still);
  button.addEventListener('click', () => {
    still = !still; set(still);
    try { still ? localStorage.setItem('still', 'yes') : localStorage.removeItem('still'); } catch {}
  });
  foot.append(' ', button);
}
