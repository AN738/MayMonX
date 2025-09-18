// This code in Not working. Future code will be added to make it work
// Chart.js


console.log("Chart.js conectado.");





document.addEventListener('DOMContentLoaded', () => {
    const canvas = document.getElementById('historialChart');
    if (!canvas) return;

    // Obtener los datos desde los atributos del canvas
    const fechas = JSON.parse(canvas.dataset.fechas);
    const tasas = JSON.parse(canvas.dataset.tasas);
    const label = canvas.dataset.label;

    const ctx = canvas.getContext('2d');
    const historialChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: fechas,
            datasets: [{
                label: label,
                data: tasas,
                borderColor: 'rgba(255, 215, 0, 0.9)',
                backgroundColor: 'rgba(255, 215, 0, 0.3)',
                borderWidth: 2,
                fill: true,
                tension: 0.3,
                pointBackgroundColor: 'rgba(255, 215, 0, 1)',
                pointRadius: 5,
                pointHoverRadius: 7,
            }]
        },
        options: {
            animation: {
                duration: 1000,
                easing: 'easeOutQuart'
            },
            scales: {
                y: {
                    beginAtZero: false
                }
            },
            plugins: {
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `Tasa: ${context.parsed.y.toFixed(4)}`;
                        }
                    }
                },
                legend: {
                    labels: {
                        color: '#fff'
                    }
                }
            }
        }
    });

    // Scroll suave hacia el gráfico
    setTimeout(() => {
        canvas.scrollIntoView({ behavior: 'smooth' });
    }, 500);
});