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
