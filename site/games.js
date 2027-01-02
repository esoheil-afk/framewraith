// "Find your game" on the gaming page. Everything stays in this page: what someone types isn't sent anywhere.
(() => {
  const box = document.getElementById('find-game'), list = document.getElementById('games');
  if (!box || !list) return;
  const say = document.getElementById('find-game-says'), cards = [...list.querySelectorAll('.game-lists > div')], folds = [...list.querySelectorAll('details')];
  const plain = text => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f'’:.,-]/g, '');
  const games = [...list.querySelectorAll('.tiles li, .rated li, .blocked li')].map(row => {
    const name = (row.querySelector('strong') || row).textContent;
    return { row, name, text: plain(name + ' ' + (row.dataset.also || '')), blocked: !!row.closest('.blocked'), mine: !!row.closest('.mine') };
  });
  let wasOpen = null;
  box.closest('.find').hidden = false;
  box.addEventListener('input', () => {
    const typed = box.value.trim(), words = plain(typed).split(/\s+/).filter(Boolean);
    const on = words.length > 0;
    if (on && !wasOpen) wasOpen = folds.map(f => f.open);
    const hits = games.filter(g => { const hit = !on || words.every(w => g.text.includes(w)); g.row.hidden = !hit; return on && hit; });
    folds.forEach((f, i) => { f.open = on ? true : wasOpen ? wasOpen[i] : f.open; f.hidden = on && !f.querySelector('li:not([hidden])'); });
    if (!on) wasOpen = null;
    cards.forEach(c => { c.hidden = on && !c.querySelector('li:not([hidden])'); });
    list.classList.toggle('finding', on);
    say.textContent = '';
    if (!on) return;
    if (!hits.length) {
      const link = document.createElement('a');
      link.href = 'https://www.protondb.com/search?q=' + encodeURIComponent(typed); link.textContent = 'Look it up on ProtonDB';
      say.append('Not on my list. That doesn\'t mean it won\'t run. ', link, '.');
    } else if (hits.length === 1) {
      const g = hits[0];
      say.textContent = g.blocked ? g.name + " doesn't run on Linux today." : g.mine ? g.name + ' runs. I played it on my own PC.' : g.name + ' runs on Linux, say other players.';
    } else {
      const no = hits.filter(g => g.blocked), yes = hits.filter(g => !g.blocked), names = l => l.map(g => g.name).join('; ');
      say.textContent = !no.length ? hits.length + ' games found, and all of them run.' : !yes.length ? hits.length + " games found. They don't run on Linux today."
        : hits.length < 5 ? 'Runs: ' + names(yes) + ". Doesn't run: " + names(no) + '.' : hits.length + ' games found. ' + no.length + " of them don't run.";
    }
  });
})();
