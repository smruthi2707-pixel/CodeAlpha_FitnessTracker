
// ========================================
// FITPULSE - PROGRESS ANALYTICS
// ========================================

document.addEventListener("DOMContentLoaded", function () {

    const dataElement = document.getElementById(
        "fitness-analytics-data"
    );

    const message = document.getElementById(
        "analyticsMessage"
    );

    if (!dataElement) {
        return;
    }

    if (typeof Chart === "undefined") {

        if (message) {
            message.hidden = false;
            message.textContent =
                "Charts could not load. Please refresh the page.";
        }

        return;
    }

    const analyticsData = JSON.parse(
        dataElement.textContent
    );


    // DEFAULT PERIOD: LAST 7 DAYS

    const labels = analyticsData.labels.slice(-7);

    const workouts = analyticsData.workouts.slice(-7);

    const water = analyticsData.water.slice(-7);

    const weight = analyticsData.weight.slice(-7);

    const waterGoal = analyticsData.water_goal;


    // CHART DEFAULTS

    Chart.defaults.color = "#CBD5E1";

    Chart.defaults.font.family =
        "Arial, sans-serif";

    Chart.defaults.borderColor =
        "rgba(255, 255, 255, 0.10)";


    // REUSABLE CHART OPTIONS

    function createOptions(unit, beginAtZero) {

        return {

            responsive: true,

            maintainAspectRatio: false,

            interaction: {
                mode: "index",
                intersect: false
            },

            plugins: {

                legend: {
                    labels: {
                        color: "#CBD5E1",
                        usePointStyle: true,
                        padding: 20
                    }
                },

                tooltip: {

                    backgroundColor: "#07152F",

                    titleColor: "#FFFFFF",

                    bodyColor: "#CBD5E1",

                    padding: 12,

                    callbacks: {

                        label: function (context) {

                            return context.dataset.label
                                + ": "
                                + context.parsed.y
                                + " "
                                + unit;
                        }
                    }
                }
            },

            scales: {

                x: {

                    grid: {
                        display: false
                    },

                    ticks: {
                        color: "#CBD5E1",
                        maxRotation: 0,
                        autoSkip: true
                    }
                },

                y: {

                    beginAtZero: beginAtZero,

                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    },

                    ticks: {

                        color: "#CBD5E1",

                        callback: function (value) {
                            return value + " " + unit;
                        }
                    }
                }
            }
        };
    }


    // ====================================
    // WORKOUT BAR CHART
    // ====================================

    const workoutChart = new Chart(

        document.getElementById("workoutChart"),

        {

            type: "bar",

            data: {

                labels: labels,

                datasets: [

                    {
                        label: "Workout Duration",

                        data: workouts,

                        backgroundColor:
                            "rgba(16,185,129,0.75)",

                        borderColor: "#34D399",

                        borderWidth: 1,

                        borderRadius: 6,

                        maxBarThickness: 45
                    }
                ]
            },

            options: createOptions("min", true)
        }
    );


    // ====================================
    // HYDRATION LINE CHART
    // ====================================

    const waterChart = new Chart(

        document.getElementById("waterChart"),

        {

            type: "line",

            data: {

                labels: labels,

                datasets: [

                    {
                        label: "Water Intake",

                        data: water,

                        borderColor: "#38BDF8",

                        backgroundColor:
                            "rgba(56,189,248,0.12)",

                        borderWidth: 3,

                        pointRadius: 4,

                        pointBackgroundColor: "#7DD3FC",

                        fill: true,

                        tension: 0
                    },

                    {
                        label: "Current Water Goal",

                        data: labels.map(
                            () => waterGoal
                        ),

                        borderColor: "#FBBF24",

                        borderWidth: 2,

                        borderDash: [6, 5],

                        pointRadius: 0,

                        fill: false
                    }
                ]
            },

            options: createOptions("ml", true)
        }
    );


    // ====================================
    // WEIGHT LINE CHART
    // ====================================

    const weightChart = new Chart(

        document.getElementById("weightChart"),

        {

            type: "line",

            data: {

                labels: labels,

                datasets: [

                    {
                        label: "Recorded Weight",

                        data: weight,

                        borderColor: "#A78BFA",

                        backgroundColor:
                            "rgba(167,139,250,0.12)",

                        borderWidth: 3,

                        pointRadius: 5,

                        pointBackgroundColor: "#C4B5FD",

                        tension: 0,

                        fill: false,

                        spanGaps: false
                    }
                ]
            },

            options: createOptions("kg", false)
        }
    );

    // ====================================
    // ANALYTICS PERIOD FILTERS
    // ====================================

    // EMPTY DATA MESSAGES

    function updateEmptyMessages(days) {

        const hasWorkouts = analyticsData.workouts
            .slice(-days)
            .some(value => value > 0);

        const hasWater = analyticsData.water
            .slice(-days)
            .some(value => value > 0);

        const hasWeight = analyticsData.weight
            .slice(-days)
            .some(value => value !== null);

        const messages = [];

        if (!hasWorkouts) {
            messages.push("No workouts logged for this period.");
        }

        if (!hasWater) {
            messages.push("No water intake logged for this period.");
        }

        if (!hasWeight) {
            messages.push("No weight measurements recorded for this period.");
        }

        if (message) {

            message.textContent = messages.join(" ");

            message.hidden = messages.length === 0;
        }
    }

    updateEmptyMessages(7);


    const filterButtons = document.querySelectorAll(
        ".analytics-filter"
    );

    const periodText = document.getElementById(
        "analyticsPeriod"
    );


    function updateCharts(days) {

        const selectedLabels =
            analyticsData.labels.slice(-days);

        const selectedWorkouts =
            analyticsData.workouts.slice(-days);

        const selectedWater =
            analyticsData.water.slice(-days);

        const selectedWeight =
            analyticsData.weight.slice(-days);


        // UPDATE WORKOUT CHART

        workoutChart.data.labels = selectedLabels;

        workoutChart.data.datasets[0].data =
            selectedWorkouts;

        workoutChart.update();


        // UPDATE HYDRATION CHART

        waterChart.data.labels = selectedLabels;

        waterChart.data.datasets[0].data =
            selectedWater;

        waterChart.data.datasets[1].data =
            selectedLabels.map(() => waterGoal);

        // Show the goal point in daily view

        waterChart.data.datasets[1].pointRadius =
            days === 1 ? 4 : 0;

        waterChart.update();


        // UPDATE WEIGHT CHART

        weightChart.data.labels = selectedLabels;

        weightChart.data.datasets[0].data =
            selectedWeight;

        weightChart.update();


        // UPDATE PERIOD DESCRIPTION

        if (days === 1) {

            periodText.textContent =
                "Showing today's records";

        } else {

            periodText.textContent =
                "Showing the last " + days + " days";
        }
    }


    // FILTER BUTTON CLICK EVENTS

    filterButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const days = Number(
                button.dataset.period
            );

            filterButtons.forEach(function (item) {

                item.classList.remove("active");

                item.setAttribute(
                    "aria-pressed",
                    "false"
                );
            });

            button.classList.add("active");

            button.setAttribute(
                "aria-pressed",
                "true"
            );

            updateCharts(days);
            updateEmptyMessages(days);

        });

    });

});
