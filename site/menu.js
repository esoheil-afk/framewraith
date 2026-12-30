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

// Screenshots are small on a phone. A tap, or Enter on a keyboard, shows the whole picture, and Back returns.
document.querySelectorAll('.bracket img, img.vm').forEach(img => {
  img.classList.add('big');
  const open = () => { location.href = img.currentSrc || img.src; };
  img.tabIndex = 0;
  img.setAttribute('role', 'button');
  img.addEventListener('click', open);
  img.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
});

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
