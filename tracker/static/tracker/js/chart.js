// Draws the "last 7 days" bar chart from data injected with {{ chart_json|json_script }}.
document.addEventListener("DOMContentLoaded", function () {
  const dataEl = document.getElementById("chart-data");
  const canvas = document.getElementById("weeklyChart");
  if (!dataEl || !canvas || typeof Chart === "undefined") return;

  const chart = JSON.parse(dataEl.textContent);

  new Chart(canvas, {
    type: "bar",
    data: {
      labels: chart.labels,
      datasets: [{
        label: "Completions",
        data: chart.data,
        backgroundColor: "rgba(79, 70, 229, 0.75)",
        borderRadius: 6,
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        y: { beginAtZero: true, ticks: { precision: 0, stepSize: 1 } },
      },
    },
  });
});