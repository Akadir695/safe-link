const canvas = document.getElementById("clicks-chart");
const rows = JSON.parse(canvas.dataset.clicks);

const colors = [
  "#2563eb", // blue
  "#7c3aed", // purple
  "#db2777", // pink
  "#dc2626", // red
  "#ea580c", // orange
  "#16a34a", // green
  "#0891b2", // teal
];

function formatDay(date) {
  return new Date(date).toLocaleDateString("en-GB", {
    weekday: "short",
    day: "numeric",
    month: "short",
    timeZone: "UTC",
  });
}

new Chart(canvas, {
  type: "bar",
  data: {
    labels: rows.map((row) => formatDay(row[0])),
    datasets: [
      {
        label: "Clicks",
        data: rows.map((row) => row[1]),
        backgroundColor: colors,
        maxBarThickness: 60,
        borderRadius: 6,
      },
    ],
  },
  options: {
    aspectRatio: 3,
    plugins: { legend: { display: false } },
    scales: {
      x: { grid: { display: false } },
      y: {
        beginAtZero: true,
        ticks: { precision: 0 },
        grid: { color: "#e2e8f0" },
        border: { display: false },
      },
    },
  },
});