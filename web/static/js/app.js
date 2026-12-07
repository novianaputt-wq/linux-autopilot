const terminalOutput = document.getElementById("terminalOutput");
const terminalStatus = document.getElementById("terminalStatus");
const executionTime = document.getElementById("executionTime");
const historyList = document.getElementById("historyList");
const historyCount = document.getElementById("historyCount");
const connectionText = document.getElementById("connectionText");
const apiDescription = document.getElementById("apiDescription");
const backendStatus = document.getElementById("backendStatus");
const backendIndicator = document.getElementById("backendIndicator");
const systemHostname = document.getElementById("systemHostname");
const systemOS = document.getElementById("systemOS");
const serverIdentity = document.getElementById("serverIdentity");
const sidebarSystemInfo = document.getElementById("sidebarSystemInfo");
const terminalHost = document.getElementById("terminalHost");
const terminalHostPrompt = document.getElementById("terminalHostPrompt");
const cpuUsage = document.getElementById("cpuUsage");
const ramUsage = document.getElementById("ramUsage");
const ramDescription = document.getElementById("ramDescription");
const automationCount = document.getElementById("automationCount");
const chartHistoryCount = document.getElementById("chartHistoryCount");
const chartEmpty = document.getElementById("chartEmpty");
const sidebar = document.getElementById("sidebar");
const appShell = document.querySelector(".app-shell");

let isRunning = false;
let activityHistory = [];
let systemChart;
let automationChart;
const metricSamples = [];

const moduleNames = {
    network: "Network Inspector",
    connection: "Connection Diagnoser",
    ssh: "SSH Security Checker",
    firewall: "Firewall Controller",
    docker: "Container Automation",
    inspector: "Container Inspector"
};

function setTerminal(text) {
    terminalOutput.textContent = text;
}

function setModuleState(id, state, label) {
    const element = document.getElementById(`state-${id}`);
    if (!element) return;
    element.className = `module-state ${state}`;
    element.textContent = label;
}

function renderHistory() {
    historyCount.textContent = activityHistory.length;
    historyList.replaceChildren();

    if (!activityHistory.length) {
        const empty = document.createElement("div");
        empty.className = "empty-history";

        const icon = document.createElement("i");
        icon.setAttribute("data-lucide", "clock-3");

        const title = document.createElement("strong");
        title.textContent = "No activity yet";

        const description = document.createElement("span");
        description.textContent = "Automation executions will appear here.";

        empty.append(icon, title, description);
        historyList.appendChild(empty);
        if (window.lucide) lucide.createIcons();
        return;
    }

    activityHistory.slice(0, 10).forEach(item => {
        const row = document.createElement("div");
        row.className = "history-item";

        const info = document.createElement("div");
        const name = document.createElement("strong");
        const time = document.createElement("small");

        name.textContent = item.name;
        time.textContent = `${new Date(item.finished_at).toLocaleString()} · ${item.duration_seconds}s`;
        info.append(name, time);

        const result = document.createElement("span");
        result.className = `history-result ${item.success ? "success" : "failed"}`;
        result.textContent = item.success ? "SUCCESS" : "FAILED";

        row.append(info, result);
        historyList.appendChild(row);
    });
}

function renderAutomationChart() {
    chartHistoryCount.textContent = activityHistory.length;
    chartEmpty.hidden = activityHistory.length > 0;
    if (!automationChart) return;

    const recentHistory = activityHistory.slice(0, 12).reverse();
    automationChart.data.labels = recentHistory.map(item => [
        item.name,
        new Date(item.finished_at).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    ]);
    automationChart.data.datasets[0].data = recentHistory.map(item => item.success ? 1 : 0);
    automationChart.data.datasets[1].data = recentHistory.map(item => item.success ? 0 : 1);
    automationChart.update();
}

async function refreshHistory() {
    try {
        const response = await fetch("/api/history");
        if (!response.ok) throw new Error(`History request failed (HTTP ${response.status})`);
        const data = await response.json();
        activityHistory = Array.isArray(data.history) ? data.history : [];
        renderHistory();
        renderAutomationChart();
    } catch (error) {
        console.error("Unable to load automation history:", error);
    }
}

async function checkConnection() {
    try {
        const response = await fetch("/api/automations");
        if (!response.ok) throw new Error("API unavailable");

        const data = await response.json();
        const count = Object.keys(data).length;

        connectionText.textContent = "Backend connected";
        backendStatus.textContent = "Online";
        automationCount.textContent = `${String(count).padStart(2, "0")} Modules`;
        apiDescription.textContent = "Flask · Ansible ready";
        backendIndicator.classList.remove("offline");
    } catch (error) {
        connectionText.textContent = "Backend unavailable";
        backendStatus.textContent = "Offline";
        automationCount.textContent = "Offline";
        apiDescription.textContent = "Cannot reach Flask API";
        backendIndicator.classList.add("offline");
    }
}

function initializeCharts() {
    if (!window.Chart) {
        console.error("Chart.js is unavailable; monitoring charts cannot be displayed.");
        chartEmpty.textContent = "Chart.js could not be loaded.";
        return;
    }

    const gridColor = "rgba(148, 163, 184, 0.1)";
    const tickColor = "#8293a9";

    systemChart = new Chart(document.getElementById("systemChart"), {
        type: "line",
        data: {
            labels: [],
            datasets: [
                {
                    label: "CPU",
                    data: [],
                    borderColor: "#42d982",
                    backgroundColor: "rgba(66, 217, 130, 0.12)",
                    fill: true,
                    tension: 0.35,
                    pointRadius: 0,
                    borderWidth: 2,
                    spanGaps: false
                },
                {
                    label: "RAM",
                    data: [],
                    borderColor: "#54b8f5",
                    backgroundColor: "rgba(84, 184, 245, 0.08)",
                    fill: true,
                    tension: 0.35,
                    pointRadius: 0,
                    borderWidth: 2,
                    spanGaps: false
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false }, ticks: { color: tickColor, maxTicksLimit: 6 } },
                y: {
                    min: 0,
                    max: 100,
                    grid: { color: gridColor },
                    ticks: { color: tickColor, callback: value => `${value}%` }
                }
            }
        }
    });

    automationChart = new Chart(document.getElementById("automationChart"), {
        type: "bar",
        data: {
            labels: [],
            datasets: [
                { label: "Success", data: [], backgroundColor: "#42d982", borderRadius: 4, barThickness: 13 },
                { label: "Failed", data: [], backgroundColor: "#fb7185", borderRadius: 4, barThickness: 13 }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: false,
            plugins: {
                legend: { display: false },
                tooltip: { callbacks: { label: context => context.raw ? context.dataset.label : "" } }
            },
            scales: {
                x: { stacked: true, grid: { display: false }, ticks: { color: tickColor, maxRotation: 0 } },
                y: {
                    stacked: true,
                    beginAtZero: true,
                    max: 1,
                    grid: { color: gridColor },
                    ticks: { display: false, stepSize: 1 }
                }
            }
        }
    });
}

function addMetricSample(metrics) {
    const timestamp = new Date();
    const cpu = Number.isFinite(metrics.cpu_percent) ? metrics.cpu_percent : null;
    const ram = Number.isFinite(metrics.ram_percent) ? metrics.ram_percent : null;

    cpuUsage.textContent = cpu === null ? "Sampling..." : `${cpu}%`;
    if (ram !== null) {
        ramUsage.textContent = `${ram}%`;
        ramDescription.textContent = `${metrics.ram_used_mb} / ${metrics.ram_total_mb} MB used`;
    }

    metricSamples.push({
        label: timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" }),
        cpu,
        ram
    });
    if (metricSamples.length > 24) metricSamples.shift();

    if (systemChart) {
        systemChart.data.labels = metricSamples.map(sample => sample.label);
        systemChart.data.datasets[0].data = metricSamples.map(sample => sample.cpu);
        systemChart.data.datasets[1].data = metricSamples.map(sample => sample.ram);
        systemChart.update();
    }
}

async function refreshMetrics() {
    try {
        const response = await fetch("/api/metrics");
        if (!response.ok) throw new Error(`Metrics request failed (HTTP ${response.status})`);
        const metrics = await response.json();
        systemHostname.textContent = metrics.hostname;
        systemOS.textContent = metrics.operating_system;
        serverIdentity.textContent = `${metrics.hostname} · ${metrics.operating_system}`;
        sidebarSystemInfo.textContent = `${metrics.hostname} · ${metrics.operating_system}`;
        terminalHost.textContent = `System: ${metrics.hostname} · ~/linux-autopilot`;
        terminalHostPrompt.textContent = metrics.hostname;
        addMetricSample(metrics);
    } catch (error) {
        console.error("Unable to load system metrics:", error);
    }
}

async function runAutomation(id, button) {
    if (isRunning) return;

    isRunning = true;
    const start = performance.now();

    document.querySelectorAll("[data-automation]").forEach(item => {
        item.disabled = true;
    });

    button.textContent = "Running...";
    setModuleState(id, "running", "RUNNING");
    terminalStatus.textContent = "EXECUTION IN PROGRESS";
    executionTime.textContent = "PLEASE WAIT";
    setTerminal(`$ ansible-playbook ${id}\n\nExecuting automation. Please wait...`);

    try {
        const response = await fetch(`/api/run/${encodeURIComponent(id)}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" }
        });

        const result = await response.json();

        if (result.output || result.error) {
            setTerminal(
                `$ ansible-playbook ${moduleNames[id]}\n\n` +
                (result.output || "") +
                (result.error ? "\n\nERROR:\n" + result.error : "")
            );
        } else {
            setTerminal(result.message || "No execution output received.");
        }

        if (!response.ok || !result.success) {
            throw new Error(result.message || `Execution failed (HTTP ${response.status})`);
        }

        setModuleState(id, "success", "SUCCESS");
        terminalStatus.textContent = "EXECUTION SUCCESSFUL";
    } catch (error) {
        setTerminal(`AUTOMATION ERROR\n\n${error.message}`);
        setModuleState(id, "failed", "FAILED");
        terminalStatus.textContent = "EXECUTION FAILED";
    } finally {
        const seconds = ((performance.now() - start) / 1000).toFixed(2);
        executionTime.textContent = `COMPLETED IN ${seconds}s`;
        await refreshHistory();

        document.querySelectorAll("[data-automation]").forEach(item => {
            item.disabled = false;
            const automationId = item.dataset.automation;
            item.replaceChildren();

            const label = document.createTextNode("Run Automation ");
            const icon = document.createElement("i");
            icon.setAttribute("data-lucide", "arrow-up-right");
            item.append(label, icon);
        });

        isRunning = false;
        if (window.lucide) lucide.createIcons();
    }
}

document.querySelectorAll("[data-automation]").forEach(button => {
    button.addEventListener("click", () => {
        runAutomation(button.dataset.automation, button);
    });
});

document.querySelectorAll(".side-nav .nav-link").forEach(link => {
    link.addEventListener("click", () => {
        document.querySelectorAll(".side-nav .nav-link").forEach(item => {
            item.classList.remove("active");
        });
        link.classList.add("active");
        sidebar.classList.remove("open");
        document.getElementById("menuToggle").setAttribute("aria-expanded", "false");
    });
});

document.getElementById("menuToggle").addEventListener("click", event => {
    if (window.matchMedia("(max-width: 760px)").matches) {
        const isOpen = sidebar.classList.toggle("open");
        event.currentTarget.setAttribute("aria-expanded", String(isOpen));
    } else {
        const isCollapsed = appShell.classList.toggle("sidebar-collapsed");
        event.currentTarget.setAttribute("aria-expanded", String(!isCollapsed));
    }
});

document.getElementById("clearTerminal").addEventListener("click", () => {
    setTerminal("Terminal cleared.\nSelect an automation module to begin.");
    terminalStatus.textContent = "SYSTEM READY";
    executionTime.textContent = "NO EXECUTION YET";
});

function updateCurrentDate() {
    document.getElementById("currentDate").textContent =
        new Date().toLocaleString(undefined, {
        weekday: "short",
        year: "numeric",
        month: "short",
        day: "numeric",
        hour: "2-digit",
        minute: "2-digit"
    });
}

updateCurrentDate();
window.setInterval(updateCurrentDate, 60000);
if (window.lucide) lucide.createIcons();
initializeCharts();
renderHistory();
checkConnection();
refreshHistory();
refreshMetrics();
window.setInterval(refreshMetrics, 5000);
window.setInterval(refreshHistory, 15000);
