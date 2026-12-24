// Each set of tabs swaps the picture in the panel it controls.
document.querySelectorAll('[role=tablist]').forEach(list => {
  const tabs = [...list.querySelectorAll('[role=tab]')];
  const panel = document.getElementById(tabs[0].getAttribute('aria-controls'));
  const shot = panel.querySelector('img');
  function pick(tab) {
    tabs.forEach(t => { const on = t === tab; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; });
    shot.src = `/img/${tab.dataset.shot}`;
    shot.alt = tab.dataset.alt;
    panel.setAttribute('aria-labelledby', tab.id);
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => pick(tab));
    tab.addEventListener('keydown', e => {
      const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (!step) return;
      e.preventDefault();
      const next = tabs[(i + step + tabs.length) % tabs.length];
      next.focus(); pick(next);
    });
  });
});

// Same answers as commands.json in the system itself.
const answers = [
  ['scp FILE USER@COMPUTER:/path/', 'Copies FILE over an encrypted connection.'],
  ['brh rollback', 'Goes back to the version before the last update after you restart.'],
  ["lspci -k | grep -A3 -E 'VGA|3D'", 'Shows the card and the driver it is using.'],
  ['free -h', "The 'available' column is what programs can still use."],
];
const chips = [...document.querySelectorAll('.chips button')];
chips.forEach(chip => chip.addEventListener('click', () => {
  chips.forEach(c => c.setAttribute('aria-pressed', c === chip));
  const [cmd, why] = answers[chip.dataset.q];
  document.getElementById('q').textContent = chip.textContent;
  document.getElementById('cmd').textContent = cmd;
  document.getElementById('cmd-why').textContent = why;
}));
