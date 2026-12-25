// Hides the rows that don't match what you type.
const find = document.getElementById('find');
const sections = [...document.querySelectorAll('section')].filter(s => s.querySelector('table'));
find.addEventListener('input', () => {
  const words = find.value.trim().toLowerCase();
  let any = false;
  sections.forEach(section => {
    let here = false;
    section.querySelectorAll('tbody tr').forEach(row => {
      row.hidden = !(row.textContent + ' ' + (row.dataset.also || '')).toLowerCase().includes(words);
      here = here || !row.hidden;
    });
    section.hidden = !here;
    any = any || here;
  });
  document.getElementById('none').hidden = any;
});
