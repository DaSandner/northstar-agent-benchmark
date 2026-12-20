const projects = [
  { name: 'Aurora launch', owner: 'Mina', status: 'active', due: 'Mar 28' },
  { name: 'Beacon research', owner: 'Jon', status: 'blocked', due: 'Apr 02' },
  { name: 'Comet archive', owner: 'Sana', status: 'archived', due: 'Feb 11' }
];
const list = document.querySelector('#project-list');
const search = document.querySelector('#search');
const status = document.querySelector('#status');
function render() {
  const query = search.value.trim().toLowerCase();
  const visible = projects.filter(project =>
    (!query || project.name.toLowerCase().includes(query)) &&
    (status.value === 'all' || project.status === status.value)
  );
  list.innerHTML = visible.length ? visible.map(project => `
    <article class="project-card"><h2>${project.name}</h2>
      <div class="meta"><span>${project.owner}</span><span class="status">${project.status} · ${project.due}</span></div>
    </article>`).join('') : '<p class="empty">No projects match these filters.</p>';
}
search.addEventListener('input', render);
status.addEventListener('change', render);
render();
