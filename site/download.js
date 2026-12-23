// Adds the newest build's name and size. The link works without this.
(async () => {
  try {
    const reply = await fetch('https://api.github.com/repos/esoheil-afk/framewraith/releases?per_page=1');
    const [release] = await reply.json();
    const parts = release.assets.filter(a => /\.part\d+$/.test(a.name));
    const bytes = parts.reduce((sum, p) => sum + p.size, 0);
    document.getElementById('build').textContent = release.name;
    document.getElementById('size').textContent = ` (${(bytes / 1e9).toFixed(1)} GB)`;
  } catch { /* the defaults on the page are fine */ }
})();
