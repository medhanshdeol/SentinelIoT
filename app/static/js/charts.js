function createChart(canvas, type, labels, values, label) {
    if (!canvas || typeof Chart === "undefined") return;

    new Chart(canvas, {
        type,
        data: {
            labels,
            datasets: [{
                label,
                data: values,
                borderColor: "#fbbf24",
                backgroundColor: type === "doughnut" ? ["#a78bfa", "#38bdf8", "#fbbf24", "#fb7185", "#a3a3a3"] : "rgba(251,191,36,.16)",
                borderWidth: 3,
                tension: .35,
                fill: type === "line",
            }],
        },
        options: { responsive: true, plugins: { legend: { display: type === "doughnut" } } },
    });
}

async function loadAnalytics() {
    try {
        const response = await fetch("/analytics/data");
        if (!response.ok) throw new Error("Unable to load analytics");
        return await response.json();
    } catch (error) {
        console.warn(error);
        return null;
    }
}

async function renderCharts() {
    const data = window.analyticsData || await loadAnalytics();
    if (!data) return;

    const timeline = data.timeline;
    createChart(document.getElementById("attackChart"), "line", timeline.labels, timeline.values, "Captured Events");
    createChart(document.getElementById("timelineChart"), "line", timeline.labels, timeline.values, "Captured Events");
    const eventTypes = data.event_types;
    createChart(document.getElementById("eventTypeChart"), "doughnut", eventTypes.labels, eventTypes.values, "Events");
}

renderCharts();
