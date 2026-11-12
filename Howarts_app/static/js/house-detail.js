(() => {
  const section = document.querySelector('.house-life');
  document.querySelectorAll('.life-pills span').forEach((item, index) => {
    if (index > 2) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.dataset.view = ['uniform', 'quidditch', 'sport'][index];
    button.innerHTML = ['✦ Uniforme diario', '✦ Equipo de Quidditch', '✦ Uniforme deportivo'][index];
    item.replaceWith(button);
  });
  const buttons = document.querySelectorAll('.life-pills [data-view]');
  if (!section || !buttons.length) return;
  const house = document.body.className.match(/house-page-(gryffindor|hufflepuff|ravenclaw|slytherin)/)?.[1];
  if (!house) return;
  const image = section.querySelector('.house-life-image');
  const setView = (view) => {
    const files = {uniform: `uniforme-${house}.png`, quidditch: `tunica-quidditch-${house}.png`, sport: `uniforme-deportivo-${house}.png`};
    const file = files[view];
    image.style.setProperty('background-image', `linear-gradient(90deg, #111a1b 0%, rgba(17,26,27,.78) 35%, rgba(17,26,27,.1)), url('/static/images/${file}')`, 'important');
    image.style.backgroundSize = 'cover';
    image.style.backgroundPosition = 'center';
    image.style.setProperty('--quidditch-image', `url('/static/images/tunica-quidditch-${house}.png')`);
    section.classList.toggle('view-sport', view === 'sport');
    section.classList.toggle('view-quidditch', view === 'quidditch');
    buttons.forEach(button => button.classList.toggle('selected', button.dataset.view === view));
  };
  buttons.forEach(button => {
    button.addEventListener('mouseover', () => setView(button.dataset.view));
    button.addEventListener('focus', () => setView(button.dataset.view));
    button.addEventListener('click', () => setView(button.dataset.view));
  });
  setView('uniform');
})();
