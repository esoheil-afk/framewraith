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

// Screenshots are small on a phone. A tap shows the whole picture, and Back returns.
document.querySelectorAll('.bracket img, img.vm').forEach(img => {
  img.classList.add('big');
  img.addEventListener('click', () => { location.href = img.currentSrc || img.src; });
});
