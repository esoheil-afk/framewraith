// Lists the newest build straight from GitHub, so this page never goes stale.
(async () => {
  const box = document.getElementById('files');
  try {
    const reply = await fetch('https://api.github.com/repos/esoheil-afk/framewraith/releases?per_page=1');
    const [release] = await reply.json();
    if (!release) {
      document.getElementById('files-note').textContent = 'The first build is on its way. Check back soon.';
      return;
    }
    const parts = release.assets.filter(a => /\.part\d+$/.test(a.name));
    const iso = parts[0].name.replace(/\.part\d+$/, '');
    const title = document.createElement('h2');
    title.textContent = release.name;
    const list = document.createElement('ul');
    for (const a of release.assets) {
      const row = document.createElement('li'), link = document.createElement('a'), size = document.createElement('span');
      link.href = a.browser_download_url;
      link.textContent = a.name;
      size.textContent = a.size > 1e6 ? `${(a.size / 1e9).toFixed(1)} GB` : 'checksum';
      row.append(link, size);
      list.append(row);
    }
    box.replaceChildren(title, list);
    document.getElementById('join-win').textContent = `copy /b ${parts.map(p => p.name).join('+')} ${iso}`;
    document.getElementById('join-nix').textContent = `cat ${iso}.part* > ${iso}`;
    document.getElementById('check').textContent = `certutil -hashfile ${iso} SHA256`;
  } catch { /* the GitHub link stays visible */ }
})();
