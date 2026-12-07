const theme = document.getElementById('theme');
theme.addEventListener('click', () => {
  const light = document.body.classList.toggle('light');
  theme.textContent = light ? 'Tema escuro' : 'Tema claro';
  theme.setAttribute('aria-pressed', String(light));
  theme.setAttribute('aria-label', light ? 'Ativar tema escuro' : 'Ativar tema claro');
});

document.querySelectorAll('[data-filter]').forEach(button => {
  button.addEventListener('click', () => {
    document.querySelectorAll('[data-filter]').forEach(item => {
      item.setAttribute('aria-pressed', String(item === button));
    });
    const projects = [...document.querySelectorAll('.project')];
    let visible = 0;
    projects.forEach(project => {
      project.hidden = button.dataset.filter !== 'all' && project.dataset.category !== button.dataset.filter;
      if (!project.hidden) visible += 1;
    });
    const status = document.getElementById('filterStatus');
    status.textContent = button.dataset.filter === 'all'
      ? `${visible} projetos listados. Demos não representam trabalhos contratados ou resultados comerciais comprovados.`
      : `${visible} ${visible === 1 ? 'projeto encontrado' : 'projetos encontrados'} nesta categoria.`;
  });
});

const datasets = {
  week: { orders: 48, done: 36, values: [5, 9, 6, 11, 7, 10], labels: ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb'] },
  month: { orders: 184, done: 151, values: [38, 51, 43, 52], labels: ['Semana 1', 'Semana 2', 'Semana 3', 'Semana 4'] }
};
document.getElementById('period').addEventListener('change', event => {
  const data = datasets[event.target.value];
  document.getElementById('orders').textContent = data.orders;
  document.getElementById('done').textContent = data.done;
  const chart = document.getElementById('chart');
  chart.replaceChildren();
  const labels = document.getElementById('chartlabels');
  labels.replaceChildren();
  data.values.forEach((value, index) => {
    const bar = document.createElement('div');
    bar.style.height = `${value / Math.max(...data.values) * 92}%`;
    chart.append(bar);
    const label = document.createElement('span');
    label.textContent = data.labels[index];
    labels.append(label);
  });
  chart.setAttribute('aria-label', `Pedidos fictícios: ${data.labels.map((label, index) => `${label}: ${data.values[index]}`).join(', ')}`);
});

document.getElementById('copy').addEventListener('click', async () => {
  const text = 'Oi, Say! Tenho interesse em: ' + document.getElementById('need').value + '.\n\n' +
    (document.getElementById('details').value.trim() || 'Gostaria de conversar sobre as possibilidades para este projeto.');
  const status = document.getElementById('copyStatus');
  const fallback = document.getElementById('copyFallback');
  try {
    await navigator.clipboard.writeText(text);
    status.textContent = 'Resumo copiado. Cole na conversa com Say.';
    fallback.hidden = true;
  } catch (error) {
    fallback.hidden = false;
    fallback.value = text;
    fallback.focus();
    fallback.select();
    status.textContent = 'Selecione e copie o resumo abaixo. Nenhuma mensagem foi enviada.';
  }
});
