/*
 * Dibuja las gráficas del dashboard.
 * Cada <canvas data-url="..."> pide su JSON al backend (design.md D6) y lo
 * pasa directo a Chart.js. Si el backend responde sin_datos, muestra el aviso.
 */
(function () {
  'use strict';

  function mostrarVacio(canvas) {
    canvas.classList.add('d-none');
    var aviso = canvas.parentElement.querySelector('.dash-grafica-vacia');
    if (aviso) aviso.classList.remove('d-none');
  }

  function dibujar(canvas) {
    fetch(canvas.dataset.url, { headers: { 'Accept': 'application/json' }, credentials: 'same-origin' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (datos) {
        if (datos.sin_datos || typeof Chart === 'undefined') { mostrarVacio(canvas); return; }
        new Chart(canvas, {
          type: datos.tipo,
          data: { labels: datos.labels, datasets: datos.datasets },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: datos.tipo === 'doughnut' || datos.tipo === 'pie' } },
          },
        });
      })
      .catch(function () { mostrarVacio(canvas); });
  }

  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.dash-grafica canvas[data-url]').forEach(dibujar);
  });
})();
