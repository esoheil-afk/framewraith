// The search. The list of what's on the site is search-data.js, and your browser looks through it by itself.
// What you type isn't sent anywhere.
(() => {
  const same = [ // words people use for the same thing
    ['price', 'cost', 'costs', 'free', 'pay', 'paid', 'money', 'license', 'subscription'],
    ['uninstall', 'uninstaller', 'remove', 'delete', 'revo', 'cleaner', 'ccleaner', 'leftovers'], ['registry', 'regedit'], ['undo', 'rollback', 'revert', 'restore'],
    ['dualboot', 'alongside', 'grub'],
    ['requirements', 'specs', 'spec', 'minimum', 'needs', 'hardware', 'memory', 'ram'],
    ['download', 'iso', 'get', 'installer'], ['install', 'setup', 'installing', 'installed'],
    ['usb', 'stick', 'flash', 'thumb', 'rufus', 'ventoy'],
    ['fps', 'performance', 'speed', 'fast', 'faster', 'slow', 'frames', 'benchmark'],
    ['nvidia', 'geforce', 'rtx', 'gtx'], ['amd', 'radeon', 'ryzen'], ['gpu', 'graphics', 'card', 'cards', 'driver', 'drivers'],
    ['antivirus', 'virus', 'malware', 'defender'], ['security', 'secure', 'safe', 'cve', 'vulnerability'],
    ['privacy', 'private', 'tracking', 'telemetry', 'ads', 'spying', 'spy', 'collect', 'collection', 'data', 'statistics', 'analytics', 'cookies'], ['ai', 'copilot', 'chatgpt', 'claude', 'assistant'],
    ['office', 'word', 'excel', 'powerpoint', '365', 'documents'], ['email', 'mail', 'outlook', 'thunderbird'],
    ['photo', 'photos', 'photoshop', 'adobe', 'gimp', 'krita'], ['video', 'videos', 'premiere', 'kdenlive', 'editing'],
    ['ntfs', 'drive', 'drives', 'disk', 'disks', 'ssd'], ['anticheat', 'cheat', 'fortnite', 'fortnight', 'valorant'],
    ['vm', 'virtual', 'vmware', 'virtualbox', 'hyperv'], ['update', 'updates', 'upgrade', 'upgrades'],
    ['error', 'problem', 'problems', 'trouble', 'broken', 'stuck', 'wrong', 'fails'],
    ['help', 'question', 'questions', 'contact', 'ask', 'support', 'faq'], ['bitlocker', 'encryption', 'encrypted', 'recovery'],
    ['checksum', 'sha256', 'hash', 'verify'], ['password', 'passwords', '1password', 'bitwarden'],
    ['account', 'accounts', 'login', 'signin', 'microsoft', 'local'], ['rgb', 'lights', 'openrgb', 'aura'], ['mac', 'macos', 'apple'],
    ['release', 'final', 'february', 'date', 'roadmap', 'version'], ['printer', 'printers', 'print', 'printing', 'scanner', 'scan'], ['nas', 'samba', 'smb', 'synology', 'share', 'shared', 'shares'], ['bluetooth', 'headset', 'controller', 'gamepad'],
    ['monitor', 'monitors', 'screens', 'display', 'multimonitor'], ['offline', 'internet'], ['backup', 'backups'], ['kernel', 'fedora', 'bazzite', 'kde', 'plasma', 'linux'],
    ['school', 'work', 'student', 'homework']
  ];
  const skip = new Set('a an the is are do does i my me it to of in on for with can how what will and or be this that you your from at if there have has much many get'.split(' '));
  const ideas = ['Will my games work?', 'Can I keep Windows?', 'What does my PC need?', 'Fortnite', 'Microsoft Office', 'Is it private?', 'Undo an update', 'Is it free?', 'Printer', 'Will I lose my files?'];
  const split = text => text.toLowerCase().replace(/['\u2019]/g, '').replace(/\b(dual|wi|anti|e)[- ](boot|booting|fi|cheat|mail)\b/g, (m, a, b) => a + (b === 'booting' ? 'boot' : b)).match(/[a-z0-9]+/g) || [];
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
  let list, words, box, field, out, note, asked;

  const load = () => asked = asked || new Promise((ok, no) => {
    const s = make('script'); s.src = '/search-data.js';
    s.onload = () => {
      list = window.searchData.map(([title, page, url, text, also]) => ({ title, page, url, text, t: split(title), p: split(page), k: split(also), b: split(text) }));
      words = new Set(list.flatMap(e => [...e.t, ...e.k, ...e.b]).concat(same.flat()));
      ok();
    };
    s.onerror = () => { asked = null; no(); };
    document.head.append(s);
  });

  // One letter wrong, missing, extra or swapped still finds the word.
  const near = (a, b) => {
    if (Math.abs(a.length - b.length) > 1 || a[0] !== b[0]) return false;
    let i = 0; while (i < a.length && a[i] === b[i]) i++;
    const x = a.slice(i), y = b.slice(i);
    return x.slice(1) === y || x === y.slice(1) || x.slice(1) === y.slice(1) || (x[0] === y[1] && x[1] === y[0] && x.slice(2) === y.slice(2));
  };
  const score = (entry, word) => {
    let best = 0;
    const look = (found, whole, part, w, long) => {
      for (const f of found) {
        if (f === w) best = Math.max(best, whole);
        else if (long && f.startsWith(w)) best = Math.max(best, part);
      }
    };
    word.forms.forEach((w, i) => {
      const less = i ? .45 : 1, long = !i && w.length > 1;
      look(entry.t, 12 * less, 8 * less, w, long); look(entry.k, 10 * less, 7 * less, w, long);
      look(entry.p, 4 * less, 3 * less, w, long); look(entry.b, 3 * less, 2 * less, w, long);
    });
    return best;
  };
  const search = text => {
    let typed = split(text); const kept = typed.filter(w => !skip.has(w)); if (kept.length) typed = kept;
    const all = typed.map(w => {
      const forms = [w]; if (w.length > 3 && w.endsWith('s')) forms.push(w.slice(0, -1));
      if (![...words].some(x => x.startsWith(w)) && w.length > 3) forms.push(...[...words].filter(x => x.length > 3 && near(w, x)).slice(0, 4));
      same.filter(g => g.some(x => forms.includes(x))).forEach(g => g.forEach(x => forms.includes(x) || forms.push(x)));
      return { forms };
    });
    const whole = split(text).join(' ');
    const rate = every => list.map((e, i) => {
      const each = all.map(w => score(e, w)), hits = each.filter(Boolean).length;
      if (!hits || (every && hits < all.length)) return null;
      const title = e.t.join(' ');
      const plus = (title === whole ? 20 : whole.length > 2 && title.includes(whole) ? 8 : 0) - (e.url.startsWith('/history#') || e.url.startsWith('/trademarks') ? 3 : 0) - (e.text ? 0 : 6);
      return { e, i, n: each.reduce((a, b) => a + b, 0) / all.length + plus + hits, forms: all.flatMap(w => w.forms) };
    }).filter(Boolean).sort((a, b) => b.n - a.n || a.i - b.i);
    const good = rate(true);
    return (good.length ? good : rate(false)).slice(0, 12);
  };

  // The words you looked for are marked in the text.
  const marked = (tag, cls, text, forms) => {
    const e = make(tag, cls);
    text.split(/([\p{L}\p{N}'\u2019]+)/u).forEach((part, i) => {
      const w = part.toLowerCase().replace(/['\u2019]/g, '');
      e.append(i % 2 && (w === forms[0] || forms.some((f, n) => f === w || (!n && f.length > 1 && w.startsWith(f)))) ? make('mark', '', part) : part);
    });
    return e;
  };
  const piece = (text, forms) => {
    const low = text.toLowerCase(); let at = -1;
    for (const f of forms) { const m = low.search(new RegExp('\\b' + f)); if (m >= 0) { at = m; break; } }
    let from = at > 70 ? low.lastIndexOf(' ', at - 50) + 1 : 0;
    let cut = text.slice(from, from + 170);
    if (from + 170 < text.length) cut = cut.slice(0, cut.lastIndexOf(' ')) + ' \u2026';
    return (from ? '\u2026 ' : '') + cut;
  };
  const show = () => {
    const text = field.value.trim(); out.replaceChildren();
    if (!text) {
      note.textContent = 'Try one of these. What you type stays in your browser.';
      const row = make('div', 'seek-ideas');
      ideas.forEach(i => { const b = make('button', '', i); b.type = 'button'; b.addEventListener('click', () => { field.value = i; show(); field.focus(); }); row.append(b); });
      out.append(row); return;
    }
    const found = search(text);
    note.textContent = found.length ? (found.length === 12 ? 'The 12 best matches' : found.length === 1 ? '1 match' : found.length + ' matches') : 'Nothing on the website matches that. Try one word, or ask me.';
    if (!found.length) { const a = make('a', 'seek-ask', 'Ask a question on GitHub'); a.href = 'https://github.com/esoheil-afk/framewraith/issues/new/choose'; out.append(a); return; }
    found.forEach(({ e, forms }) => {
      const a = make('a', 'seek-hit'); a.href = e.url;
      a.append(marked('b', '', e.title, forms), make('i', '', e.page));
      if (e.text) a.append(marked('span', '', piece(e.text, forms), forms));
      out.append(a);
    });
  };
  const build = () => {
    box = make('dialog', 'seek-box'); box.setAttribute('aria-label', 'Search this website');
    const top = make('div', 'seek-top');
    field = make('input'); field.type = 'search'; field.placeholder = 'Search: games, Office, dual boot\u2026'; field.setAttribute('aria-label', 'What are you looking for?');
    field.autocomplete = 'off'; field.spellcheck = false; field.enterKeyHint = 'search';
    const shut = make('button', 'seek-shut', 'Close'); shut.type = 'button'; shut.addEventListener('click', () => box.close());
    note = make('p', 'seek-note'); note.setAttribute('role', 'status'); out = make('div', 'seek-out');
    top.append(field, shut); box.append(top, note, out); document.body.append(box);
    field.addEventListener('input', show);
    box.addEventListener('click', e => { if (e.target === box || e.target.closest('.seek-hit')) box.close(); });
    box.addEventListener('keydown', e => {
      const hits = [...out.querySelectorAll('a,button')], at = hits.indexOf(document.activeElement);
      if (e.key === 'ArrowDown' && hits.length) { e.preventDefault(); hits[Math.min(at + 1, hits.length - 1)].focus(); }
      else if (e.key === 'ArrowUp' && at >= 0) { e.preventDefault(); (hits[at - 1] || field).focus(); }
      else if (e.key === 'Enter' && document.activeElement === field && field.value.trim() && hits.length) { e.preventDefault(); hits[0].click(); }
    });
  };
  const open = () => {
    if (!box) build();
    if (box.open) return;
    const menu = document.querySelector('.menu'); if (menu) menu.open = false;
    box.showModal(); field.focus(); field.select(); note.textContent = 'One moment\u2026';
    load().then(show, () => { note.textContent = "The search didn't load. Check your connection and try again."; });
  };
  document.querySelectorAll('.seek').forEach(b => b.addEventListener('click', open));
  document.addEventListener('keydown', e => {
    const writing = e.target.closest('input,textarea,select');
    if ((e.key === '/' && !writing && !e.ctrlKey && !e.metaKey) || (e.key === 'k' && (e.ctrlKey || e.metaKey))) { e.preventDefault(); open(); }
  });

  // An answer that is folded up opens by itself when a link leads to it.
  const unfold = () => {
    let spot; try { spot = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch { return; }
    if (!spot) return;
    const fold = spot.closest('details'); if (fold && !fold.open) { fold.open = true; spot.scrollIntoView(); }
    spot.classList.remove('seen'); void spot.offsetWidth; spot.classList.add('seen');
  };
  addEventListener('hashchange', unfold); if (location.hash) unfold();
})();
