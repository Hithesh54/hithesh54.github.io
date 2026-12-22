const archive = document.querySelector('#courses');
const query = archive.querySelector('[type=search]');
const degree = archive.querySelector('select');
const published = archive.querySelector('[type=checkbox]');
const normalize = text => text.toLowerCase().replace(/[^a-z0-9]/g, '');
function filterCourses() {
  let total = 0;
  for (const section of archive.querySelectorAll('[data-level]')) {
    let shown = 0;
    for (const card of section.querySelectorAll('.card')) {
      card.hidden = (degree.selectedIndex !== 0 && degree.value !== section.dataset.level)
        || (published.checked && Number(card.dataset.count) === 0)
        || !normalize(card.textContent).includes(normalize(query.value));
      if (!card.hidden) shown++;
    }
    section.hidden = shown === 0;
    total += shown;
  }
  archive.querySelector('[role=status]').textContent = total
    ? total + (total === 1 ? ' class' : ' classes') : 'No matches. Try another search or clear the filters.';
}
archive.addEventListener('input', filterCourses);
window.addEventListener('pageshow', filterCourses);
