const API_BASE = `${window.location.protocol}//${window.location.hostname}:5000`;
const USE_CAMERA_API = true;
const CAMERA_API_BASE = `${window.location.protocol}//${window.location.hostname}:8001`;
const CAMERA_STREAM_URL = `${CAMERA_API_BASE}/api/camera/stream`;
const CAMERA_STATUS_URL = `${CAMERA_API_BASE}/api/camera/status`;
const USE_LOCAL_CAMERA = true;

const POLL_SENSORS_MS = 1000;
const CONTROL_API_KEY = "thisisiotpprojectsixsevensixseven";
const POLL_THRESHOLDS_MS = 5000;
const POLL_CAMERA_MS = 1000;
const CAMERA_RETRY_MS = 1500;
const CHART_POINTS = 60;
const ACTIVITY_SMOOTHING_WINDOW = 6;
const ACTIVITY_LOW_THRESHOLD = 18;
const ACTIVITY_HIGH_THRESHOLD = 60;

const elements = {
  connectionPill: document.getElementById("connectionPill"),
  disconnectedBanner: document.getElementById("disconnectedBanner"),
  emergencyBanner: document.getElementById("emergencyBanner"),
  simulationLabel: document.getElementById("simulationLabel"),
  simToggle: document.getElementById("simToggle"),
  powerToggleBtn: document.getElementById("powerToggleBtn"),
  powerStatus: document.getElementById("powerStatus"),
  powerModal: document.getElementById("powerModal"),
  powerModalTitle: document.getElementById("powerModalTitle"),
  powerModalBody: document.getElementById("powerModalBody"),
  powerCancelBtn: document.getElementById("powerCancelBtn"),
  powerConfirmBtn: document.getElementById("powerConfirmBtn"),
  dashboardPageBtn: document.getElementById("dashboardPageBtn"),
  recordsPageBtn: document.getElementById("recordsPageBtn"),
  cameraPageBtn: document.getElementById("cameraPageBtn"),
  dashboardPage: document.getElementById("dashboardPage"),
  recordsPage: document.getElementById("recordsPage"),
  cameraPage: document.getElementById("cameraPage"),
  cameraFeed: document.getElementById("cameraFeed"),
  detectionOverlay: document.getElementById("detectionOverlay"),
  cameraStage: document.querySelector(".camera-stage"),
  chartOverlay: document.getElementById("chartOverlay"),
  overlayTitle: document.getElementById("overlayTitle"),
  overlaySubtitle: document.getElementById("overlaySubtitle"),
  overlayCloseBtn: document.getElementById("overlayCloseBtn"),
  overlayChart: document.getElementById("overlayChart"),
  mildInterval: document.getElementById("mildInterval"),
  criticalInterval: document.getElementById("criticalInterval"),
  aggregationMethod: document.getElementById("aggregationMethod"),
  overlayThreshold: document.getElementById("overlayThreshold"),
  overlayUpdateBtn: document.getElementById("overlayUpdateBtn"),
  alertConfigModal: document.getElementById("alertConfigModal"),
  alertConfigModalTitle: document.getElementById("alertConfigModalTitle"),
  alertConfigModalBody: document.getElementById("alertConfigModalBody"),
  alertConfigCancelBtn: document.getElementById("alertConfigCancelBtn"),
  alertConfigConfirmBtn: document.getElementById("alertConfigConfirmBtn"),
  fishPresenceStatus: document.getElementById("fishPresenceStatus"),
  activityScoreStatus: document.getElementById("activityScoreStatus"),
  activityStateStatus: document.getElementById("activityStateStatus"),
  cameraLiveCard: document.getElementById("cameraLiveCard"),
  cameraAlertLabel: document.getElementById("cameraAlertLabel"),
  cameraAlertList: document.getElementById("cameraAlertList"),
  cameraAlertEmpty: document.getElementById("cameraAlertEmpty"),
  cameraAlertModal: document.getElementById("cameraAlertModal"),
  cameraAlertCancelBtn: document.getElementById("cameraAlertCancelBtn"),
  cameraAlertConfirmBtn: document.getElementById("cameraAlertConfirmBtn"),
  fanStatus: document.getElementById("fanStatus"),
  buzzerStatus: document.getElementById("buzzerStatus"),
  overflowStatus: document.getElementById("overflowStatus"),
  shockStatus: document.getElementById("shockStatus"),
  reedStatus: document.getElementById("reedStatus"),
  waterPresenceStatus: document.getElementById("waterPresenceStatus"),
  buzzerAutoBtn: document.getElementById("buzzerAutoBtn"),
  buzzerManualBtn: document.getElementById("buzzerManualBtn"),
  statusSafetyCard: document.getElementById("statusSafetyCard"),
  statusAlertLabel: document.getElementById("statusAlertLabel"),
  statusOverlay: document.getElementById("statusOverlay"),
  statusOverlayCloseBtn: document.getElementById("statusOverlayCloseBtn"),
  safetyEventList: document.getElementById("safetyEventList"),
  safetyEmptyState: document.getElementById("safetyEmptyState"),
  safetyCheckModal: document.getElementById("safetyCheckModal"),
  safetyCheckModal2: document.getElementById("safetyCheckModal2"),
  safetyCheckCancelBtn: document.getElementById("safetyCheckCancelBtn"),
  safetyCheckConfirmBtn: document.getElementById("safetyCheckConfirmBtn"),
  safetyCheckCancelBtn2: document.getElementById("safetyCheckCancelBtn2"),
  safetyCheckConfirmBtn2: document.getElementById("safetyCheckConfirmBtn2"),
  fanAutoBtn: document.getElementById("fanAutoBtn"),
  fanManualBtn: document.getElementById("fanManualBtn"),
  fanOnBtn: document.getElementById("fanOnBtn"),
  fanOffBtn: document.getElementById("fanOffBtn"),
  buzzerOnBtn: document.getElementById("buzzerOnBtn"),
  buzzerOffBtn: document.getElementById("buzzerOffBtn"),
  buzzerSilenceBtn: document.getElementById("buzzerSilenceBtn"),
  reedAutoBtn: document.getElementById("reedAutoBtn"),
  reedManualBtn: document.getElementById("reedManualBtn"),
  reedOnBtn: document.getElementById("reedOnBtn"),
  reedOffBtn: document.getElementById("reedOffBtn"),
  shockAutoBtn: document.getElementById("shockAutoBtn"),
  shockManualBtn: document.getElementById("shockManualBtn"),
  shockOnBtn: document.getElementById("shockOnBtn"),
  shockOffBtn: document.getElementById("shockOffBtn"),
  thresholdForm: document.getElementById("thresholdForm"),
  minWaterLevel: document.getElementById("minWaterLevel"),
  maxWaterLevel: document.getElementById("maxWaterLevel"),
  maxWaterTemp: document.getElementById("maxWaterTemp"),
  maxAmbientTemp: document.getElementById("maxAmbientTemp"),
  toast: document.getElementById("toast"),
  recordsRangeValue: document.getElementById("recordsRangeValue"),
  recordsRangeUnit: document.getElementById("recordsRangeUnit"),
  recordsMaxPoints: document.getElementById("recordsMaxPoints"),
  recordsLoadBtn: document.getElementById("recordsLoadBtn"),
  recordsStatus: document.getElementById("recordsStatus"),
  recordsTableBody: document.getElementById("recordsTableBody"),
  recordsTableWrap: document.getElementById("recordsTableWrap"),
  recordsChartWrap: document.getElementById("recordsChartWrap"),
  recordsChartWaterTemp: document.getElementById("recordsChartWaterTemp"),
  recordsChartWaterLevel: document.getElementById("recordsChartWaterLevel"),
  recordsChartAmbientTemp: document.getElementById("recordsChartAmbientTemp"),
  recordsChartHumidity: document.getElementById("recordsChartHumidity"),
  recordsChartPressure: document.getElementById("recordsChartPressure"),
  recordsChartActivity: document.getElementById("recordsChartActivity"),
  recordsTableBtn: document.getElementById("recordsTableBtn"),
  recordsChartBtn: document.getElementById("recordsChartBtn"),
  cameraMildInterval: document.getElementById("cameraMildInterval"),
  cameraCriticalInterval: document.getElementById("cameraCriticalInterval"),
  cameraAggregation: document.getElementById("cameraAggregation"),
  cameraAlertApplyBtn: document.getElementById("cameraAlertApplyBtn"),
  cameraAlertRemoveBtn: document.getElementById("cameraAlertRemoveBtn"),
  cameraAlertRemoveModal: document.getElementById("cameraAlertRemoveModal"),
  cameraAlertRemoveModal2: document.getElementById("cameraAlertRemoveModal2"),
  cameraAlertRemoveCancelBtn: document.getElementById("cameraAlertRemoveCancelBtn"),
  cameraAlertRemoveCancelBtn2: document.getElementById("cameraAlertRemoveCancelBtn2"),
  cameraAlertRemoveConfirmBtn: document.getElementById("cameraAlertRemoveConfirmBtn"),
  cameraAlertRemoveConfirmBtn2: document.getElementById("cameraAlertRemoveConfirmBtn2"),
  alertRemoveModal: document.getElementById("alertRemoveModal"),
  alertRemoveModal2: document.getElementById("alertRemoveModal2"),
  alertRemoveCancelBtn: document.getElementById("alertRemoveCancelBtn"),
  alertRemoveCancelBtn2: document.getElementById("alertRemoveCancelBtn2"),
  alertRemoveConfirmBtn: document.getElementById("alertRemoveConfirmBtn"),
  alertRemoveConfirmBtn2: document.getElementById("alertRemoveConfirmBtn2"),
  overlayRemoveBtn: document.getElementById("overlayRemoveBtn"),
  dashboardAlertList: document.getElementById("dashboardAlertList"),
  dashboardAlertEmpty: document.getElementById("dashboardAlertEmpty"),
  dashboardAlertModal: document.getElementById("dashboardAlertModal"),
  dashboardAlertModal2: document.getElementById("dashboardAlertModal2"),
  dashboardAlertCancelBtn: document.getElementById("dashboardAlertCancelBtn"),
  dashboardAlertConfirmBtn: document.getElementById("dashboardAlertConfirmBtn"),
  dashboardAlertCancelBtn2: document.getElementById("dashboardAlertCancelBtn2"),
  dashboardAlertConfirmBtn2: document.getElementById("dashboardAlertConfirmBtn2"),
};

let connected = false;
let emergencyStopActive = false;
let fanMode = "auto";
let reedMode = "auto";
let shockMode = "auto";
let buzzerMode = "auto";
let fanState = null;
let buzzerState = null;
let reedState = null;
let shockState = null;
let thresholdsState = {};
let activeChartKey = null;
let overlayChart = null;
let lastBuzzerCritical = false;
const pendingToggle = {
  fan: { state: null, until: 0 },
  buzzer: { state: null, until: 0 },
  reed: { state: null, until: 0 },
  shock: { state: null, until: 0 },
};
const TOGGLE_PENDING_MS = 1500;
let pollingInterval = null;
let thresholdsInterval = null;
let simulationInterval = null;
let thresholdsEditing = false;
let showDetectionOverlay = false;
let lastFishPresent = false;
let cameraInterval = null;
let cameraRetryTimer = null;
let powerOn = true;
const recordsCharts = {};
const safetyEvents = [];
let lastShockActive = false;
let lastReedActive = false;
let pendingSafetyCheckId = null;

const timeLabels = [];
const timeStamps = [];
const series = {
  waterLevel: [],
  waterTemp: [],
  ambientTemp: [],
  humidity: [],
  pressure: [],
};
const alertSeries = {
  waterLevel: [],
  waterTemp: [],
  ambientTemp: [],
  humidity: [],
  pressure: [],
};
const alertTimeStamps = {
  waterLevel: [],
  waterTemp: [],
  ambientTemp: [],
  humidity: [],
  pressure: [],
};
const ALERT_HISTORY_LIMIT = 1800;

const activityLabels = [];
const activitySeries = [];
const activityBuffer = [];
const activityTimeStamps = [];
const activityScoreHistory = [];
const ACTIVITY_HISTORY_LIMIT_SEC = 3600;

const chartTheme = {
  borderColor: "#1f6feb",
  backgroundColor: "rgba(31, 111, 235, 0.15)",
  gridColor: "rgba(0,0,0,0.08)",
  textColor: "#1c1c1c",
};

const CHART_CONFIGS = {
  waterLevel: {
    title: "Water Level",
    unit: "% full",
    seriesKey: "waterLevel",
    chartType: "line",
    thresholdType: "range",
    minKey: "minWaterLevelPct",
    maxKey: "maxWaterLevelPct",
  },
  waterTemp: {
    title: "Water Temperature",
    unit: "°C",
    seriesKey: "waterTemp",
    chartType: "line",
    thresholdType: "max",
    maxKey: "maxWaterTempC",
  },
  ambientTemp: {
    title: "Ambient Temperature",
    unit: "°C",
    seriesKey: "ambientTemp",
    chartType: "line",
    thresholdType: "max",
    maxKey: "maxAmbientTempC",
  },
  humidity: {
    title: "Humidity",
    unit: "% RH",
    seriesKey: "humidity",
    chartType: "line",
    thresholdType: null,
  },
  pressure: {
    title: "Pressure",
    unit: "hPa",
    seriesKey: "pressure",
    chartType: "line",
    thresholdType: null,
  },
};

const alertConfigs = {
  waterLevel: { mildMin: null, criticalMin: null, method: "" },
  waterTemp: { mildMin: null, criticalMin: null, method: "" },
  ambientTemp: { mildMin: null, criticalMin: null, method: "" },
  humidity: { mildMin: null, criticalMin: null, method: "" },
  pressure: { mildMin: null, criticalMin: null, method: "" },
};

const alertStates = {
  waterLevel: "NORMAL",
  waterTemp: "NORMAL",
  ambientTemp: "NORMAL",
  humidity: "NORMAL",
  pressure: "NORMAL",
};

const alertRuntime = {
  waterLevel: { breachStart: null },
  waterTemp: { breachStart: null },
  ambientTemp: { breachStart: null },
  humidity: { breachStart: null },
  pressure: { breachStart: null },
};

const dashboardAlertEvents = {
  waterLevel: [],
  waterTemp: [],
  ambientTemp: [],
};
let pendingDashboardAlert = { chartKey: null, id: null };

const doughnutTextPlugin = {
  id: "doughnutText",
  beforeDraw(chart, args, options) {
    const { ctx } = chart;
    const value = options.value || 0;
    ctx.save();
    ctx.font = "700 28px 'Space Grotesk', sans-serif";
    ctx.fillStyle = "#1c1c1c";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const { width, height } = chart;
    ctx.fillText(`${Math.round(value)}%`, width / 2, height / 2 - 4);
    ctx.font = "500 12px 'Space Grotesk', sans-serif";
    ctx.fillStyle = "#6d6a66";
    ctx.fillText("Level", width / 2, height / 2 + 18);
    ctx.restore();
  },
};

const cameraAlertConfig = { mildMin: null, criticalMin: null, method: "" };
const cameraAlertRuntime = {
  state: "NORMAL",
  resetAt: 0,
};
let lastCameraAlertState = "NORMAL";
let latestActivityScore = null;
const CAMERA_ALERT_MIN_WINDOW = 5; // seconds
const cameraAlertEvents = [];
let pendingCameraAlertId = null;

let waterLevelChart;
let waterTempChart;
let ambientTempChart;
let humidityChart;
let pressureChart;
let activityChart;

function initCharts() {
  const doughnutCtx = document.getElementById("waterLevelChart").getContext("2d");
  waterLevelChart = new Chart(doughnutCtx, {
    type: "doughnut",
    data: {
      labels: ["Level", "Remaining"],
      datasets: [
        {
          data: [0, 100],
          backgroundColor: ["#2a9d6f", "#e6e1db"],
          borderWidth: 0,
        },
      ],
    },
    options: {
      responsive: true,
      cutout: "75%",
      plugins: {
        legend: { display: false },
        tooltip: { enabled: false },
        doughnutText: { value: 0 },
      },
    },
    plugins: [doughnutTextPlugin],
  });

  waterTempChart = createLineChart("waterTempChart", "#1f6feb");
  ambientTempChart = createLineChart("ambientTempChart", "#ff8f3d");
  humidityChart = createLineChart("humidityChart", "#2a9d6f");
  pressureChart = createLineChart("pressureChart", "#6f42c1");
  activityChart = createLineChart("activityChart", "#1c7c56");
}

function createLineChart(canvasId, color) {
  const ctx = document.getElementById(canvasId).getContext("2d");
  return new Chart(ctx, {
    type: "line",
    data: {
      labels: [],
      datasets: [
        {
          data: [],
          borderColor: color,
          backgroundColor: `${color}22`,
          borderWidth: 2,
          pointRadius: 0,
          tension: 0.3,
          fill: true,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: {
          grid: { color: chartTheme.gridColor },
          ticks: { color: chartTheme.textColor, maxTicksLimit: 5 },
        },
        y: {
          grid: { color: chartTheme.gridColor },
          ticks: { color: chartTheme.textColor, maxTicksLimit: 5 },
        },
      },
      plugins: {
        legend: { display: false },
        tooltip: { enabled: true },
      },
    },
  });
}

function createOverlayChart(config) {
  const ctx = elements.overlayChart.getContext("2d");
  return new Chart(ctx, {
    type: config.chartType,
    data: {
      labels: [...timeLabels],
      datasets: [
        {
          data: [...(series[config.seriesKey] || [])],
          borderColor: chartTheme.borderColor,
          backgroundColor: chartTheme.backgroundColor,
          borderWidth: 2,
          pointRadius: 0,
          tension: 0.3,
          fill: true,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: {
          grid: { color: chartTheme.gridColor },
          ticks: { color: chartTheme.textColor, maxTicksLimit: 10 },
        },
        y: {
          grid: { color: chartTheme.gridColor },
          ticks: { color: chartTheme.textColor, maxTicksLimit: 8 },
        },
      },
      plugins: {
        legend: { display: false },
        tooltip: { enabled: true },
      },
    },
  });
}

function updateDoughnut(value) {
  const val = Math.max(0, Math.min(100, value));
  waterLevelChart.data.datasets[0].data = [val, 100 - val];
  waterLevelChart.options.plugins.doughnutText.value = val;
  waterLevelChart.update();
}

function appendLabel(label) {
  if (timeLabels.length >= CHART_POINTS) {
    timeLabels.shift();
    timeStamps.shift();
  }
  timeLabels.push(label);
  timeStamps.push(Date.now());
}

function pushAlertSeries(seriesKey, value) {
  const arr = alertSeries[seriesKey];
  const tsArr = alertTimeStamps[seriesKey];
  if (!arr || !tsArr) return;
  const numeric = typeof value === "number" ? value : Number(value);
  const safeValue = Number.isNaN(numeric) ? null : numeric;
  if (tsArr.length >= ALERT_HISTORY_LIMIT) {
    tsArr.shift();
    if (arr.length > 0) arr.shift();
  }
  tsArr.push(Date.now());
  arr.push(safeValue);
}

function pushSeries(seriesKey, value) {
  const arr = series[seriesKey];
  if (arr.length >= CHART_POINTS) {
    arr.shift();
  }
  const numeric = typeof value === "number" ? value : Number(value);
  arr.push(Number.isNaN(numeric) ? null : numeric);
}

function syncCharts() {
  const labels = [...timeLabels];
  waterTempChart.data.labels = labels;
  ambientTempChart.data.labels = labels;
  humidityChart.data.labels = labels;
  pressureChart.data.labels = labels;

  waterTempChart.data.datasets[0].data = [...series.waterTemp];
  ambientTempChart.data.datasets[0].data = [...series.ambientTemp];
  humidityChart.data.datasets[0].data = [...series.humidity];
  pressureChart.data.datasets[0].data = [...series.pressure];

  waterTempChart.update();
  ambientTempChart.update();
  humidityChart.update();
  pressureChart.update();
}

function appendActivityLabel(label) {
  if (activityLabels.length >= CHART_POINTS) {
    activityLabels.shift();
  }
  activityLabels.push(label);
}

function pushActivityScore(value) {
  if (activitySeries.length >= CHART_POINTS) {
    activitySeries.shift();
  }
  activitySeries.push(value);
}

function smoothActivityScore(rawValue) {
  activityBuffer.push(rawValue);
  if (activityBuffer.length > ACTIVITY_SMOOTHING_WINDOW) {
    activityBuffer.shift();
  }
  const sum = activityBuffer.reduce((acc, value) => acc + value, 0);
  return sum / activityBuffer.length;
}

function syncActivityChart() {
  activityChart.data.labels = [...activityLabels];
  activityChart.data.datasets[0].data = [...activitySeries];
  activityChart.update();
}

function setConnectionState(isConnected) {
  connected = isConnected;
  if (isConnected) {
    elements.connectionPill.textContent = "Connected";
    elements.connectionPill.className = "pill pill--on";
    elements.disconnectedBanner.classList.add("hidden");
  } else {
    elements.connectionPill.textContent = "Disconnected";
    elements.connectionPill.className = "pill pill--off";
    elements.disconnectedBanner.classList.remove("hidden");
  }
}

function setPill(el, label, type) {
  el.textContent = label;
  el.className = `pill ${type}`.trim();
}

function formatSafetyTimestamp(ts) {
  const date = new Date(ts);
  return date.toLocaleString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
}

function addSafetyEvent(type) {
  safetyEvents.push({
    id: `${type}-${Date.now()}-${Math.random().toString(16).slice(2)}`,
    type,
    ts: Date.now(),
    checked: false,
  });
  updateSafetyCard();
  if (elements.statusOverlay && !elements.statusOverlay.classList.contains("hidden")) {
    renderSafetyOverlay();
  }
}

function updateSafetyCard() {
  const hasPending = safetyEvents.some((event) => !event.checked);
  if (elements.statusSafetyCard) {
    elements.statusSafetyCard.classList.toggle("card--warning", hasPending);
  }
  if (elements.statusAlertLabel) {
    elements.statusAlertLabel.textContent = hasPending ? "– Possible fault" : "";
    elements.statusAlertLabel.className = hasPending
      ? "alert-status alert-status--warning"
      : "alert-status";
  }
}

function renderSafetyOverlay() {
  if (!elements.safetyEventList || !elements.safetyEmptyState) return;
  elements.safetyEventList.innerHTML = "";
  const pending = safetyEvents.filter((event) => !event.checked);
  const anyEvents = safetyEvents.length > 0;
  elements.safetyEmptyState.classList.toggle("hidden", anyEvents);

  safetyEvents.forEach((event) => {
    const item = document.createElement("div");
    item.className = `safety-item${event.checked ? " safety-item--checked" : ""}`;

    const meta = document.createElement("div");
    meta.className = "safety-item__meta";
    const title = document.createElement("strong");
    title.textContent = event.type === "shock" ? "Shock sensor triggered" : "Reed switch triggered";
    const time = document.createElement("span");
    time.textContent = `Time: ${formatSafetyTimestamp(event.ts)}`;
    meta.appendChild(title);
    meta.appendChild(time);

    const action = document.createElement("div");
    const button = document.createElement("button");
    button.className = "btn";
    button.type = "button";
    if (event.checked) {
      button.textContent = "Checked";
      button.disabled = true;
    } else {
      button.textContent = "Check";
      button.addEventListener("click", () => openSafetyCheckModal(event.id));
    }
    action.appendChild(button);

    item.appendChild(meta);
    item.appendChild(action);
    elements.safetyEventList.appendChild(item);
  });

  if (!anyEvents || pending.length === 0) {
    elements.safetyEmptyState.classList.remove("hidden");
  }
}

function openSafetyOverlay() {
  if (!elements.statusOverlay) return;
  elements.statusOverlay.classList.remove("hidden");
  elements.statusOverlay.setAttribute("aria-hidden", "false");
  document.body.classList.add("overlay-open");
  renderSafetyOverlay();
}

function closeSafetyOverlay() {
  if (!elements.statusOverlay) return;
  elements.statusOverlay.classList.add("hidden");
  elements.statusOverlay.setAttribute("aria-hidden", "true");
  document.body.classList.remove("overlay-open");
}

function openSafetyCheckModal(eventId) {
  pendingSafetyCheckId = eventId;
  if (elements.safetyCheckModal) {
    elements.safetyCheckModal.classList.remove("hidden");
  }
}

function closeSafetyCheckModals() {
  if (elements.safetyCheckModal) {
    elements.safetyCheckModal.classList.add("hidden");
  }
  if (elements.safetyCheckModal2) {
    elements.safetyCheckModal2.classList.add("hidden");
  }
}

function closeDashboardAlertModals() {
  if (elements.dashboardAlertModal) {
    elements.dashboardAlertModal.classList.add("hidden");
  }
  if (elements.dashboardAlertModal2) {
    elements.dashboardAlertModal2.classList.add("hidden");
  }
}

function applyEmergencyStop(active) {
  emergencyStopActive = active;
  elements.emergencyBanner.classList.toggle("hidden", !active);
  const disable = active;
  const controls = [
    elements.fanAutoBtn,
    elements.fanManualBtn,
    elements.fanOnBtn,
    elements.fanOffBtn,
    elements.buzzerAutoBtn,
    elements.buzzerManualBtn,
    elements.buzzerOnBtn,
    elements.buzzerOffBtn,
    elements.buzzerSilenceBtn,
    elements.reedAutoBtn,
    elements.reedManualBtn,
    elements.reedOnBtn,
    elements.reedOffBtn,
    elements.shockAutoBtn,
    elements.shockManualBtn,
    elements.shockOnBtn,
    elements.shockOffBtn,
    elements.simToggle,
    elements.minWaterLevel,
    elements.maxWaterLevel,
    elements.maxWaterTemp,
    elements.maxAmbientTemp,
    elements.thresholdForm.querySelector("button"),
  ];
  controls.forEach((btn) => {
    btn.disabled = disable;
  });
}

function renderStatus(data) {
  setPill(elements.fanStatus, data.fanOn ? "ON" : "OFF", data.fanOn ? "pill--on" : "pill--off");
  setPill(elements.buzzerStatus, data.buzzerOn ? "ACTIVE" : "INACTIVE", data.buzzerOn ? "pill--alert" : "pill--neutral");
  setPill(elements.overflowStatus, data.overflow ? "OVERFLOW" : "SAFE", data.overflow ? "pill--off" : "pill--on");
  setPill(elements.shockStatus, data.shock ? "DISTURBANCE" : "NORMAL", data.shock ? "pill--alert" : "pill--on");
  if (typeof data.reedSwitch === "boolean") {
    setPill(elements.reedStatus, data.reedSwitch ? "CLOSED" : "OPEN", data.reedSwitch ? "pill--alert" : "pill--on");
  }
  setPill(elements.waterPresenceStatus, data.waterPresence ? "PRESENT" : "LOW/ABSENT", data.waterPresence ? "pill--on" : "pill--alert");
  if (data.shock && !lastShockActive) {
    addSafetyEvent("shock");
  }
  lastShockActive = !!data.shock;
  if (typeof data.reedSwitch === "boolean") {
    if (data.reedSwitch && !lastReedActive) {
      addSafetyEvent("reed");
    }
    lastReedActive = !!data.reedSwitch;
  }
  applyEmergencyStop(!!data.emergencyStop);
  if (typeof data.systemOn === "boolean") {
    powerOn = data.systemOn;
    elements.powerToggleBtn.textContent = powerOn ? "Power Off" : "Power On";
    setPill(elements.powerStatus, powerOn ? "Powered On" : "Powered Off", powerOn ? "pill--on" : "pill--off");
    elements.powerToggleBtn.classList.toggle("active", !powerOn);
  }
  syncToggleStateFromData(data);
  applyToggleStates();
}

function updateChartsFromSensor(data) {
  const ts = new Date(Date.now());
  const label = ts.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
  appendLabel(label);
  pushSeries("waterLevel", data.waterLevelPct);
  pushSeries("waterTemp", data.waterTempC);
  pushSeries("ambientTemp", data.ambientTempC);
  pushSeries("humidity", data.humidityPct);
  pushSeries("pressure", data.pressureHpa);
  pushAlertSeries("waterLevel", data.waterLevelPct);
  pushAlertSeries("waterTemp", data.waterTempC);
  pushAlertSeries("ambientTemp", data.ambientTempC);
  pushAlertSeries("humidity", data.humidityPct);
  pushAlertSeries("pressure", data.pressureHpa);
  updateDoughnut(data.waterLevelPct);
  syncCharts();
}

function getActivityState(score) {
  if (score >= ACTIVITY_HIGH_THRESHOLD) {
    return { label: "HIGH", type: "pill--alert" };
  }
  if (score >= ACTIVITY_LOW_THRESHOLD) {
    return { label: "NORMAL", type: "pill--on" };
  }
  return { label: "LOW", type: "pill--neutral" };
}

function computeAggregateValues(values, method) {
  if (!values.length) return null;
  const sorted = [...values].sort((a, b) => a - b);
  if (method === "median") {
    const mid = Math.floor(sorted.length / 2);
    if (sorted.length % 2 === 0) {
      return (sorted[mid - 1] + sorted[mid]) / 2;
    }
    return sorted[mid];
  }
  const sum = values.reduce((acc, val) => acc + val, 0);
  return sum / values.length;
}

function aggregateActivity(windowMin, method) {
  if (!windowMin || !method) return null;
  const cutoff = Math.max(Date.now() - windowMin * 60000, cameraAlertRuntime.resetAt || 0);
  const values = [];
  for (let i = activityTimeStamps.length - 1; i >= 0; i -= 1) {
    if (activityTimeStamps[i] < cutoff) break;
    const value = activityScoreHistory[i];
    if (typeof value === "number") values.push(value);
  }
  return computeAggregateValues(values, method);
}

function activityLevelFromScore(score) {
  if (typeof score !== "number") return null;
  if (score >= ACTIVITY_HIGH_THRESHOLD) return "HIGH";
  if (score <= ACTIVITY_LOW_THRESHOLD) return "LOW";
  return null;
}

async function postAlertReset(metrics) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/alerts/reset`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ metrics }),
  });
  if (!res.ok) throw new Error("alert reset failed");
  return res.json();
}

async function postCameraAlertState(state) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/camera_alert`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ state }),
  });
  if (!res.ok) throw new Error("camera alert failed");
  return res.json();
}

function setCameraAlertUi(state) {
  const isWarning = state.startsWith("WARNING");
  const isCritical = state.startsWith("CRITICAL");
  if (elements.cameraLiveCard) {
    elements.cameraLiveCard.classList.toggle("card--warning", isWarning);
    elements.cameraLiveCard.classList.toggle("card--critical", isCritical);
  }
  if (elements.cameraAlertLabel) {
    if (isWarning || isCritical) {
      const isLow = state.endsWith("LOW");
      const detail = isLow ? "low activity rate" : "high activity rate";
      const prefix = isWarning ? "warning" : "critical";
      elements.cameraAlertLabel.textContent = `- ${prefix}, ${detail}`;
      elements.cameraAlertLabel.className = `alert-status ${
        isCritical ? "alert-status--critical" : "alert-status--warning"
      }`;
    } else {
      elements.cameraAlertLabel.textContent = "";
      elements.cameraAlertLabel.className = "alert-status";
    }
  }
}

function recordCameraAlert(state) {
  if (state === "NORMAL") return;
  if (!state.startsWith("CRITICAL")) return;
  cameraAlertEvents.unshift({
    id: `${state}-${Date.now()}-${Math.random().toString(16).slice(2)}`,
    state,
    ts: Date.now(),
    checked: false,
  });
  renderCameraAlertList();
}

function renderCameraAlertList() {
  if (!elements.cameraAlertList || !elements.cameraAlertEmpty) return;
  elements.cameraAlertList.innerHTML = "";
  elements.cameraAlertEmpty.classList.toggle("hidden", cameraAlertEvents.length > 0);
  cameraAlertEvents.forEach((alert) => {
    const item = document.createElement("div");
    const isCritical = alert.state.startsWith("CRITICAL");
    const isWarning = alert.state.startsWith("WARNING");
    item.className = `safety-item${isCritical ? " safety-item--critical" : ""}${
      isWarning ? " safety-item--warning" : ""
    }${alert.checked ? " safety-item--checked" : ""}`;

    const meta = document.createElement("div");
    meta.className = "safety-item__meta";
    const title = document.createElement("strong");
    title.textContent = alert.state
      .replace("WARNING_", "Warning - ")
      .replace("CRITICAL_", "Critical - ")
      .replace("_", " ")
      .toLowerCase()
      .replace(/\b\w/g, (ch) => ch.toUpperCase());
    const time = document.createElement("span");
    time.textContent = `Time: ${new Date(alert.ts).toLocaleString()}`;
    meta.appendChild(title);
    meta.appendChild(time);

    const action = document.createElement("div");
    const button = document.createElement("button");
    button.className = "btn";
    button.type = "button";
    if (alert.checked) {
      button.textContent = "Checked";
      button.disabled = true;
    } else {
      button.textContent = "Check";
      button.addEventListener("click", () => {
        pendingCameraAlertId = alert.id;
        elements.cameraAlertModal.classList.remove("hidden");
      });
    }
    action.appendChild(button);

    item.appendChild(meta);
    item.appendChild(action);
    elements.cameraAlertList.appendChild(item);
  });
}

function getDashboardAlertList(chartKey) {
  if (!chartKey) return [];
  if (!dashboardAlertEvents[chartKey]) {
    dashboardAlertEvents[chartKey] = [];
  }
  return dashboardAlertEvents[chartKey];
}

function recordDashboardAlert(chartKey, state) {
  if (state !== "CRITICAL") return;
  const list = getDashboardAlertList(chartKey);
  list.unshift({
    id: `${chartKey}-${Date.now()}-${Math.random().toString(16).slice(2)}`,
    chartKey,
    state,
    ts: Date.now(),
    checked: false,
  });
  if (activeChartKey === chartKey) {
    renderDashboardAlertList();
  }
}

function renderDashboardAlertList() {
  if (!elements.dashboardAlertList || !elements.dashboardAlertEmpty) return;
  if (!activeChartKey) {
    elements.dashboardAlertList.innerHTML = "";
    elements.dashboardAlertEmpty.classList.remove("hidden");
    return;
  }
  const list = getDashboardAlertList(activeChartKey);
  elements.dashboardAlertList.innerHTML = "";
  elements.dashboardAlertEmpty.classList.toggle("hidden", list.length > 0);
  list.forEach((alert) => {
    const item = document.createElement("div");
    item.className = `safety-item safety-item--critical${alert.checked ? " safety-item--checked" : ""}`;

    const meta = document.createElement("div");
    meta.className = "safety-item__meta";
    const title = document.createElement("strong");
    const chartTitle = CHART_CONFIGS[alert.chartKey]?.title || "Alert";
    title.textContent = `Critical - ${chartTitle}`;
    const time = document.createElement("span");
    time.textContent = `Time: ${new Date(alert.ts).toLocaleString()}`;
    meta.appendChild(title);
    meta.appendChild(time);

    const action = document.createElement("div");
    const button = document.createElement("button");
    button.className = "btn";
    button.type = "button";
    if (alert.checked) {
      button.textContent = "Checked";
      button.disabled = true;
    } else {
      button.textContent = "Check";
      button.addEventListener("click", () => {
        pendingDashboardAlert = { chartKey: alert.chartKey, id: alert.id };
        if (elements.dashboardAlertModal) {
          elements.dashboardAlertModal.classList.remove("hidden");
        }
      });
    }
    action.appendChild(button);

    item.appendChild(meta);
    item.appendChild(action);
    elements.dashboardAlertList.appendChild(item);
  });
}

function evaluateCameraAlert(currentScore) {
  const { mildMin, criticalMin, method } = cameraAlertConfig;
  if (!mildMin || !criticalMin || !method) {
    cameraAlertRuntime.state = "NORMAL";
    setCameraAlertUi("NORMAL");
    if (lastCameraAlertState !== "NORMAL") {
      lastCameraAlertState = "NORMAL";
      postCameraAlertState("NORMAL").catch(() => {});
    }
    return;
  }

  const now = Date.now();
  const elapsedSec = (now - (cameraAlertRuntime.resetAt || now)) / 1000;
  if (elapsedSec < CAMERA_ALERT_MIN_WINDOW) {
    cameraAlertRuntime.state = "NORMAL";
  } else {
    const mildAgg = aggregateActivity(mildMin, method);
    const criticalAgg = aggregateActivity(criticalMin, method);
    const mildType = activityLevelFromScore(mildAgg);
    const criticalType = activityLevelFromScore(criticalAgg);

    if (elapsedSec >= criticalMin * 60 && criticalType === "HIGH") {
      cameraAlertRuntime.state = "CRITICAL_HIGH";
    } else if (elapsedSec >= criticalMin * 60 && criticalType === "LOW") {
      cameraAlertRuntime.state = "CRITICAL_LOW";
    } else if (elapsedSec >= mildMin * 60 && mildType === "HIGH") {
      cameraAlertRuntime.state = "WARNING_HIGH";
    } else if (elapsedSec >= mildMin * 60 && mildType === "LOW") {
      cameraAlertRuntime.state = "WARNING_LOW";
    } else {
      cameraAlertRuntime.state = "NORMAL";
    }
  }

  const nextState = cameraAlertRuntime.state || "NORMAL";
  setCameraAlertUi(nextState);
  if (nextState === "NORMAL") {
    cameraAlertRuntime.suppressed = false;
  }
  if (nextState !== lastCameraAlertState) {
    lastCameraAlertState = nextState;
    postCameraAlertState(nextState).catch(() => {});
    recordCameraAlert(nextState);
  }
}

function updateCameraMetrics(data) {
  const fishPresent = data?.fish_present ?? data?.fishPresent;
  const activityScore = data?.activity_score ?? data?.activityScore;

  if (typeof fishPresent === "boolean") {
    lastFishPresent = fishPresent;
    setPill(elements.fishPresenceStatus, fishPresent ? "TRUE" : "FALSE", fishPresent ? "pill--on" : "pill--off");
    const showOverlay = showDetectionOverlay && fishPresent;
    elements.detectionOverlay.classList.toggle("hidden", !showOverlay);
  }

  if (typeof activityScore === "number") {
    const clampedScore = Math.max(0, Math.min(100, activityScore));
    latestActivityScore = clampedScore;
    const smoothedScore = smoothActivityScore(clampedScore);
    const label = new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
    appendActivityLabel(label);
    pushActivityScore(smoothedScore);
    syncActivityChart();
    setPill(elements.activityScoreStatus, `${Math.round(smoothedScore)}`, "pill--neutral");

    const state = getActivityState(smoothedScore);
    setPill(elements.activityStateStatus, state.label, state.type);

    const now = Date.now();
    activityTimeStamps.push(now);
    activityScoreHistory.push(clampedScore);
    const cutoff = now - ACTIVITY_HISTORY_LIMIT_SEC * 1000;
    while (activityTimeStamps.length && activityTimeStamps[0] < cutoff) {
      activityTimeStamps.shift();
      activityScoreHistory.shift();
    }
  }

  evaluateCameraAlert(latestActivityScore);
}

function showToast(message, isError = false) {
  elements.toast.textContent = message;
  elements.toast.style.background = isError ? "#d64545" : "#1c1c1c";
  elements.toast.classList.remove("hidden");
  setTimeout(() => {
    elements.toast.classList.add("hidden");
  }, 2200);
}

async function fetchWithTimeout(url, options = {}, timeoutMs = 2500) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetch(url, { ...options, signal: controller.signal });
    clearTimeout(timeout);
    return res;
  } catch (error) {
    clearTimeout(timeout);
    throw error;
  }
}

function formatRecordsValue(value, digits = 2) {
  if (typeof value !== "number" || Number.isNaN(value)) return "--";
  return value.toFixed(digits);
}

function formatRecordsTime(ts) {
  if (!ts) return "--";
  return new Date(ts * 1000).toLocaleString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
}

async function fetchHistory(minutes, maxPoints) {
  const res = await fetchWithTimeout(`${API_BASE}/api/history?minutes=${minutes}&max_points=${maxPoints}`, {}, 8000);
  if (!res.ok) throw new Error("history fetch failed");
  return res.json();
}

function renderRecordsTable(points) {
  if (!elements.recordsTableBody) return;
  elements.recordsTableBody.innerHTML = "";
  [...points].reverse().forEach((point) => {
    const row = document.createElement("tr");
    const values = [
      formatRecordsTime(point.ts),
      formatRecordsValue(point.waterTempC),
      formatRecordsValue(point.waterLevelPct, 1),
      formatRecordsValue(point.ambientTempC),
      formatRecordsValue(point.humidityPct, 1),
      formatRecordsValue(point.pressureHpa, 1),
      formatRecordsValue(point.activityScore, 0),
      typeof point.activityState === "string" && point.activityState ? point.activityState : "--",
      typeof point.fanOn === "boolean" ? (point.fanOn ? "ON" : "OFF") : "--",
      typeof point.buzzerOn === "boolean" ? (point.buzzerOn ? "ON" : "OFF") : "--",
      typeof point.shock === "boolean" ? (point.shock ? "ON" : "OFF") : "--",
      typeof point.reedSwitch === "boolean" ? (point.reedSwitch ? "ON" : "OFF") : "--",
      typeof point.systemOn === "boolean" ? (point.systemOn ? "ON" : "OFF") : "--",
    ];
    values.forEach((value) => {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.appendChild(cell);
    });
    elements.recordsTableBody.appendChild(row);
  });
}

function renderRecordsChart(points) {
  const labels = points.map((point) => formatRecordsTime(point.ts));
  const configs = [
    {
      key: "waterTemp",
      canvas: elements.recordsChartWaterTemp,
      label: "Water Temp (°C)",
      color: "#1f6feb",
      data: points.map((point) => point.waterTempC ?? null),
    },
    {
      key: "waterLevel",
      canvas: elements.recordsChartWaterLevel,
      label: "Water Level (%)",
      color: "#2a9d6f",
      data: points.map((point) => point.waterLevelPct ?? null),
    },
    {
      key: "ambientTemp",
      canvas: elements.recordsChartAmbientTemp,
      label: "Ambient Temp (°C)",
      color: "#d64545",
      data: points.map((point) => point.ambientTempC ?? null),
    },
    {
      key: "humidity",
      canvas: elements.recordsChartHumidity,
      label: "Humidity (%)",
      color: "#d79c2f",
      data: points.map((point) => point.humidityPct ?? null),
    },
    {
      key: "pressure",
      canvas: elements.recordsChartPressure,
      label: "Pressure (hPa)",
      color: "#6d6a66",
      data: points.map((point) => point.pressureHpa ?? null),
    },
    {
      key: "activityScore",
      canvas: elements.recordsChartActivity,
      label: "Activity Score",
      color: "#1c7c56",
      data: points.map((point) => point.activityScore ?? null),
    },
  ];

  configs.forEach((config) => {
    if (!config.canvas) return;
    const chartConfig = {
      type: "line",
      data: {
        labels,
        datasets: [
          {
            label: config.label,
            data: config.data,
            borderColor: config.color,
            backgroundColor: "rgba(31,111,235,0.08)",
            tension: 0.3,
            pointRadius: 0,
            borderWidth: 2,
          },
        ],
      },
      options: {
        maintainAspectRatio: false,
        interaction: {
          mode: "index",
          intersect: false,
        },
        plugins: {
          legend: {
            display: false,
          },
          zoom: {
            pan: {
              enabled: true,
              mode: "x",
              modifierKey: "shift",
            },
            zoom: {
              wheel: {
                enabled: true,
              },
              pinch: {
                enabled: true,
              },
              drag: {
                enabled: true,
                backgroundColor: "rgba(31, 111, 235, 0.15)",
                borderColor: "rgba(31, 111, 235, 0.6)",
                borderWidth: 1,
              },
              mode: "x",
            },
          },
        },
        scales: {
          x: {
            ticks: {
              maxTicksLimit: 6,
            },
          },
        },
      },
    };

    if (recordsCharts[config.key]) {
      recordsCharts[config.key].data = chartConfig.data;
      recordsCharts[config.key].options = chartConfig.options;
      recordsCharts[config.key].update();
    } else {
      recordsCharts[config.key] = new Chart(config.canvas, chartConfig);
    }
  });
}

function setRecordsView(mode) {
  const showChart = mode === "chart";
  if (elements.recordsChartWrap) {
    elements.recordsChartWrap.classList.toggle("hidden", !showChart);
  }
  if (elements.recordsTableWrap) {
    elements.recordsTableWrap.classList.toggle("hidden", showChart);
  }
  if (elements.recordsTableBtn && elements.recordsChartBtn) {
    elements.recordsTableBtn.classList.toggle("active", mode === "table");
    elements.recordsChartBtn.classList.toggle("active", mode === "chart");
  }
  if (showChart) {
    Object.values(recordsCharts).forEach((chart) => chart.resize());
  }
}

async function getSensors() {
  const res = await fetchWithTimeout(`${API_BASE}/api/sensors`);
  if (!res.ok) throw new Error("sensor fetch failed");
  return res.json();
}

async function getThresholds() {
  const res = await fetchWithTimeout(`${API_BASE}/api/thresholds`);
  if (!res.ok) throw new Error("thresholds fetch failed");
  const data = await res.json();
  thresholdsState = { ...thresholdsState, ...data };
  return data;
}

async function postThresholds(payload) {
  const prevThresholds = { ...thresholdsState };
  const res = await fetchWithTimeout(`${API_BASE}/api/thresholds`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("thresholds update failed");
  thresholdsState = { ...thresholdsState, ...payload };
  const resetAllAlerts =
    ("alertMildMin" in payload ||
      "alertCriticalMin" in payload ||
      "alertAggregation" in payload) &&
    (prevThresholds.alertMildMin !== thresholdsState.alertMildMin ||
      prevThresholds.alertCriticalMin !== thresholdsState.alertCriticalMin ||
      prevThresholds.alertAggregation !== thresholdsState.alertAggregation);

  if (resetAllAlerts) {
    Object.values(alertRuntime).forEach((runtime) => {
      runtime.breachStart = null;
    });
  } else {
    if (prevThresholds.maxWaterTempC !== thresholdsState.maxWaterTempC) {
      alertRuntime.waterTemp.breachStart = null;
    }
    if (prevThresholds.maxAmbientTempC !== thresholdsState.maxAmbientTempC) {
      alertRuntime.ambientTemp.breachStart = null;
    }
    if (
      prevThresholds.minWaterLevelPct !== thresholdsState.minWaterLevelPct ||
      prevThresholds.maxWaterLevelPct !== thresholdsState.maxWaterLevelPct
    ) {
      alertRuntime.waterLevel.breachStart = null;
    }
  }
  return res.json();
}

async function postSystemControl(state) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/system`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ state }),
  });
  if (!res.ok) throw new Error("system control failed");
  return res.json();
}

async function postFanMode(mode) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/fan/mode`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ mode }),
  });
  if (!res.ok) throw new Error("fan mode failed");
  return res.json();
}

async function postFanState(state) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/fan`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ state }),
  });
  if (!res.ok) throw new Error("fan control failed");
  return res.json();
}

async function postReedMode(mode) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/reed/mode`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ mode }),
  });
  if (!res.ok) throw new Error("reed mode failed");
  return res.json();
}

async function postReedState(state) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/reed`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ state }),
  });
  if (!res.ok) throw new Error("reed control failed");
  return res.json();
}

async function postShockMode(mode) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/shock/mode`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ mode }),
  });
  if (!res.ok) throw new Error("shock mode failed");
  return res.json();
}

async function postShockState(state) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/shock`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ state }),
  });
  if (!res.ok) throw new Error("shock control failed");
  return res.json();
}

async function postBuzzerControl(state) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/buzzer`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ state }),
  });
  if (!res.ok) throw new Error("buzzer control failed");
  return res.json();
}

async function postBuzzerMode(mode) {
  const res = await fetchWithTimeout(`${API_BASE}/api/control/buzzer/mode`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": CONTROL_API_KEY },
    body: JSON.stringify({ mode }),
  });
  if (!res.ok) throw new Error("buzzer mode failed");
  return res.json();
}

function setFanMode(mode) {
  fanMode = mode;
  elements.fanAutoBtn.classList.toggle("active", mode === "auto");
  elements.fanManualBtn.classList.toggle("active", mode === "manual");

  const manualEnabled = mode === "manual" && !emergencyStopActive;
  elements.fanOnBtn.disabled = !manualEnabled;
  elements.fanOffBtn.disabled = !manualEnabled;
}

function setToggleButtons(onBtn, offBtn, isOn) {
  if (typeof isOn !== "boolean") return;
  onBtn.classList.toggle("active", isOn);
  offBtn.classList.toggle("active", !isOn);
}

function setReedMode(mode) {
  reedMode = mode;
  elements.reedAutoBtn.classList.toggle("active", mode === "auto");
  elements.reedManualBtn.classList.toggle("active", mode === "manual");

  const manualEnabled = mode === "manual" && !emergencyStopActive;
  elements.reedOnBtn.disabled = !manualEnabled;
  elements.reedOffBtn.disabled = !manualEnabled;
}

function setBuzzerMode(mode) {
  buzzerMode = mode;
  elements.buzzerAutoBtn.classList.toggle("active", mode === "auto");
  elements.buzzerManualBtn.classList.toggle("active", mode === "manual");

  const manualEnabled = mode === "manual" && !emergencyStopActive;
  const autoEnabled = mode === "auto" && !emergencyStopActive;
  elements.buzzerOnBtn.disabled = !manualEnabled;
  elements.buzzerOffBtn.disabled = !manualEnabled;
  elements.buzzerSilenceBtn.disabled = !autoEnabled;
}

function setShockMode(mode) {
  shockMode = mode;
  elements.shockAutoBtn.classList.toggle("active", mode === "auto");
  elements.shockManualBtn.classList.toggle("active", mode === "manual");

  const manualEnabled = mode === "manual" && !emergencyStopActive;
  elements.shockOnBtn.disabled = !manualEnabled;
  elements.shockOffBtn.disabled = !manualEnabled;
}

function syncToggleStateFromData(data) {
  const now = Date.now();
  if (typeof data.fanOn === "boolean") {
    const next = data.fanOn ? "ON" : "OFF";
    if (pendingToggle.fan.state && pendingToggle.fan.until > now && next !== pendingToggle.fan.state) {
      // Keep optimistic state until backend catches up.
    } else {
      pendingToggle.fan.state = null;
      fanState = next;
    }
  }
  if (typeof data.buzzerOn === "boolean") {
    const next = data.buzzerOn ? "ON" : "OFF";
    if (pendingToggle.buzzer.state && pendingToggle.buzzer.until > now && next !== pendingToggle.buzzer.state) {
      // Keep optimistic state until backend catches up.
    } else {
      pendingToggle.buzzer.state = null;
      buzzerState = next;
    }
  }
  if (typeof data.buzzerMode === "string") {
    const nextMode = data.buzzerMode.toLowerCase() === "manual" ? "manual" : "auto";
    setBuzzerMode(nextMode);
  }
  if (typeof data.reedSwitch === "boolean") {
    const next = data.reedSwitch ? "ON" : "OFF";
    if (pendingToggle.reed.state && pendingToggle.reed.until > now && next !== pendingToggle.reed.state) {
      // Keep optimistic state until backend catches up.
    } else {
      pendingToggle.reed.state = null;
      reedState = next;
    }
  }
  if (typeof data.shock === "boolean") {
    const next = data.shock ? "ON" : "OFF";
    if (pendingToggle.shock.state && pendingToggle.shock.until > now && next !== pendingToggle.shock.state) {
      // Keep optimistic state until backend catches up.
    } else {
      pendingToggle.shock.state = null;
      shockState = next;
    }
  }
}

function applyToggleStates() {
  if (fanMode === "manual") {
    setToggleButtons(elements.fanOnBtn, elements.fanOffBtn, fanState === "ON");
  }
  if (buzzerMode === "manual") {
    setToggleButtons(elements.buzzerOnBtn, elements.buzzerOffBtn, buzzerState === "ON");
  }
  if (reedMode === "manual") {
    setToggleButtons(elements.reedOnBtn, elements.reedOffBtn, reedState === "ON");
  }
  if (shockMode === "manual") {
    setToggleButtons(elements.shockOnBtn, elements.shockOffBtn, shockState === "ON");
  }
}

function updateThresholdInputs(values) {
  if (thresholdsEditing) return;
  if (typeof values.minWaterLevelPct === "number") elements.minWaterLevel.value = values.minWaterLevelPct;
  if (typeof values.maxWaterLevelPct === "number") elements.maxWaterLevel.value = values.maxWaterLevelPct;
  if (typeof values.maxWaterTempC === "number") elements.maxWaterTemp.value = values.maxWaterTempC;
  if (typeof values.maxAmbientTempC === "number") elements.maxAmbientTemp.value = values.maxAmbientTempC;
}

function clampInterval(value) {
  if (value === "" || value === null || value === undefined) return null;
  const numeric = Number(value);
  if (Number.isNaN(numeric)) return 5;
  return Math.min(30, Math.max(1, numeric));
}

function getThresholdInfo(chartKey) {
  const config = CHART_CONFIGS[chartKey];
  if (!config || !config.thresholdType) return null;
  const toNumber = (value) => {
    if (typeof value === "number") return value;
    if (typeof value === "string" && value.trim() !== "") {
      const parsed = Number(value);
      return Number.isNaN(parsed) ? null : parsed;
    }
    return null;
  };
  if (config.thresholdType === "max") {
    const maxValue = toNumber(thresholdsState[config.maxKey]);
    if (maxValue === null) return null;
    return { type: "max", value: maxValue };
  }
  if (config.thresholdType === "range") {
    const minValue = toNumber(thresholdsState[config.minKey]);
    const maxValue = toNumber(thresholdsState[config.maxKey]);
    if (minValue === null && maxValue === null) return null;
    return { type: "range", minValue, maxValue };
  }
  return null;
}

function computeAggregate(values, method) {
  const filtered = values.filter((value) => typeof value === "number");
  if (!filtered.length) return null;
  if (method === "median") {
    const sorted = [...filtered].sort((a, b) => a - b);
    const mid = Math.floor(sorted.length / 2);
    if (sorted.length % 2 === 0) {
      return (sorted[mid - 1] + sorted[mid]) / 2;
    }
    return sorted[mid];
  }
  const sum = filtered.reduce((acc, value) => acc + value, 0);
  return sum / filtered.length;
}

function aggregateForWindow(seriesKey, minutes, method) {
  const since = Date.now() - minutes * 60 * 1000;
  const values = [];
  const tsArr = alertTimeStamps[seriesKey];
  if (tsArr && tsArr.length > 0) {
    for (let i = 0; i < tsArr.length; i += 1) {
      if (tsArr[i] < since) continue;
      values.push(alertSeries[seriesKey]?.[i]);
    }
  } else {
    for (let i = 0; i < timeStamps.length; i += 1) {
      if (timeStamps[i] < since) continue;
      values.push(series[seriesKey]?.[i]);
    }
  }
  return computeAggregate(values, method);
}

function evaluateAlertForChart(chartKey) {
  const config = CHART_CONFIGS[chartKey];
  if (!config || !config.seriesKey) return "NORMAL";
  const thresholds = getThresholdInfo(chartKey);
  if (!thresholds) return "NORMAL";

  const { mildMin, criticalMin, method } = alertConfigs[chartKey];
  if (!mildMin || !criticalMin || !method) return "NORMAL";
  const mildValue = aggregateForWindow(config.seriesKey, mildMin, method);
  const criticalValue = aggregateForWindow(config.seriesKey, criticalMin, method);
  if (mildValue === null || criticalValue === null) return "NORMAL";

  const mildBreached =
    thresholds.type === "max"
      ? mildValue > thresholds.value
      : (typeof thresholds.minValue === "number" && mildValue < thresholds.minValue) ||
        (typeof thresholds.maxValue === "number" && mildValue > thresholds.maxValue);
  const criticalBreached =
    thresholds.type === "max"
      ? criticalValue > thresholds.value
      : (typeof thresholds.minValue === "number" && criticalValue < thresholds.minValue) ||
        (typeof thresholds.maxValue === "number" && criticalValue > thresholds.maxValue);

  const runtime = alertRuntime[chartKey];
  const now = Date.now();

  if (!mildBreached) {
    runtime.breachStart = null;
    return "NORMAL";
  }

  if (!runtime.breachStart) {
    runtime.breachStart = now;
    return "NORMAL";
  }

  const elapsedMin = (now - runtime.breachStart) / 60000;

  if (elapsedMin >= criticalMin && criticalBreached) {
    return "CRITICAL";
  }
  if (elapsedMin >= mildMin && mildBreached) {
    return "WARNING";
  }
  return "NORMAL";
}

function updateCardAlert(chartKey, state) {
  const card = document.querySelector(`.chart-card[data-chart="${chartKey}"]`);
  if (!card) return;
  const label = card.querySelector("[data-alert-label]");
  card.classList.remove("card--warning", "card--critical");
  if (label) {
    label.textContent = "";
    label.classList.remove("alert-status--warning", "alert-status--critical");
  }
  if (state === "WARNING") {
    card.classList.add("card--warning");
    if (label) {
      label.textContent = "– Warning";
      label.classList.add("alert-status--warning");
    }
  }
  if (state === "CRITICAL") {
    card.classList.add("card--critical");
    if (label) {
      label.textContent = "– Critical";
      label.classList.add("alert-status--critical");
    }
  }
}

function applyOverlayState(state) {
  elements.chartOverlay.classList.remove("chart-overlay--warning", "chart-overlay--critical");
  if (state === "WARNING") {
    elements.chartOverlay.classList.add("chart-overlay--warning");
  }
  if (state === "CRITICAL") {
    elements.chartOverlay.classList.add("chart-overlay--critical");
  }
}

function updateOverlayPanel(chartKey) {
  const config = CHART_CONFIGS[chartKey];
  if (!config) return;
  elements.overlayTitle.textContent = config.title;
  elements.overlaySubtitle.textContent = `Unit: ${config.unit}`;
  const thresholds = getThresholdInfo(chartKey);
  if (!thresholds) {
    elements.overlayThreshold.textContent = "Not configured";
  } else if (thresholds.type === "max") {
    elements.overlayThreshold.textContent = `> ${thresholds.value}`;
  } else {
    const minText = typeof thresholds.minValue === "number" ? thresholds.minValue : "--";
    const maxText = typeof thresholds.maxValue === "number" ? thresholds.maxValue : "--";
    elements.overlayThreshold.textContent = `${minText} - ${maxText}`;
  }
  const configState = alertConfigs[chartKey];
  elements.mildInterval.value = configState.mildMin ?? "";
  elements.criticalInterval.value = configState.criticalMin ?? "";
  elements.aggregationMethod.value = configState.method || "";
}

function refreshOverlayChart(chartKey) {
  const config = CHART_CONFIGS[chartKey];
  if (!config || !overlayChart) return;
  overlayChart.data.labels = [...timeLabels];
  overlayChart.data.datasets[0].data = [...(series[config.seriesKey] || [])];
  overlayChart.update();
}

function openChartOverlay(chartKey) {
  const config = CHART_CONFIGS[chartKey];
  if (!config) return;
  activeChartKey = chartKey;
  updateOverlayPanel(chartKey);
  elements.chartOverlay.classList.remove("hidden");
  elements.chartOverlay.setAttribute("aria-hidden", "false");
  document.body.classList.add("overlay-open");
  if (overlayChart) {
    overlayChart.destroy();
  }
  overlayChart = createOverlayChart(config);
  applyOverlayState(alertStates[chartKey]);
  renderDashboardAlertList();
}

function closeChartOverlay() {
  activeChartKey = null;
  elements.chartOverlay.classList.add("hidden");
  elements.chartOverlay.setAttribute("aria-hidden", "true");
  document.body.classList.remove("overlay-open");
  if (overlayChart) {
    overlayChart.destroy();
    overlayChart = null;
  }
}

function updateBuzzerFromAlerts() {
  const criticalActive = Object.values(alertStates).some((state) => state === "CRITICAL");
  if (criticalActive === lastBuzzerCritical) return;
  lastBuzzerCritical = criticalActive;
  postBuzzerControl(criticalActive ? "ON" : "OFF").catch(() => {});
}

function evaluateAllAlerts() {
  Object.keys(CHART_CONFIGS).forEach((chartKey) => {
    const prevState = alertStates[chartKey];
    const state = evaluateAlertForChart(chartKey);
    if (state === "CRITICAL" && prevState !== "CRITICAL") {
      recordDashboardAlert(chartKey, state);
    }
    alertStates[chartKey] = state;
    updateCardAlert(chartKey, state);
  });
  if (activeChartKey) {
    applyOverlayState(alertStates[activeChartKey]);
    updateOverlayPanel(activeChartKey);
    renderDashboardAlertList();
  }
  updateBuzzerFromAlerts();
}

function updateTopbarHeight() {
  const topbar = document.querySelector(".topbar");
  if (!topbar) return;
  document.documentElement.style.setProperty("--topbar-height", `${topbar.offsetHeight + 28}px`);
}

function startPolling() {
  stopPolling();
  pollingInterval = setInterval(async () => {
    try {
      const data = await getSensors();
      if (!connected) setConnectionState(true);
      renderStatus(data);
      if (!emergencyStopActive) {
        setFanMode(fanMode);
        setReedMode(reedMode);
        setShockMode(shockMode);
      }
      updateChartsFromSensor(data);
      updateCameraMetrics(data);
      evaluateAllAlerts();
      if (activeChartKey) {
        refreshOverlayChart(activeChartKey);
      }
    } catch (error) {
      if (connected) setConnectionState(false);
    }
  }, POLL_SENSORS_MS);

  thresholdsInterval = setInterval(async () => {
    try {
      const data = await getThresholds();
      updateThresholdInputs(data);
      evaluateAllAlerts();
    } catch (error) {
      if (connected) setConnectionState(false);
    }
  }, POLL_THRESHOLDS_MS);
}

function stopPolling() {
  if (pollingInterval) clearInterval(pollingInterval);
  if (thresholdsInterval) clearInterval(thresholdsInterval);
  pollingInterval = null;
  thresholdsInterval = null;
}

function startSimulation() {
  stopPolling();
  elements.simulationLabel.classList.remove("hidden");
  setConnectionState(true);
  let t = 0;
  simulationInterval = setInterval(() => {
    t += 1;
    const data = {
      ts: new Date().toISOString(),
      waterLevelPct: 60 + 10 * Math.sin(t / 10),
      waterTempC: 24 + 1.5 * Math.sin(t / 12),
      ambientTempC: 26 + 2 * Math.cos(t / 14),
      humidityPct: 55 + 8 * Math.sin(t / 8),
      pressureHpa: 1010 + 2 * Math.sin(t / 20),
      fanOn: t % 10 > 5,
      buzzerOn: t % 30 > 25,
      buzzerMode: "AUTO",
      overflow: false,
      shock: t % 40 > 35,
      reedSwitch: t % 18 > 9,
      waterPresence: true,
      emergencyStop: false,
      fish_present: t % 12 > 6,
      activity_score: 40 + 35 * Math.sin(t / 6),
    };
    renderStatus(data);
    updateChartsFromSensor(data);
    updateCameraMetrics(data);
    evaluateAllAlerts();
    if (activeChartKey) {
      refreshOverlayChart(activeChartKey);
    }
  }, POLL_SENSORS_MS);
}

function stopSimulation() {
  if (simulationInterval) clearInterval(simulationInterval);
  simulationInterval = null;
  elements.simulationLabel.classList.add("hidden");
  setConnectionState(false);
  startPolling();
}

function validateThresholds(minLevel, maxLevel, maxTemp, maxAmbientTemp) {
  if (Number.isNaN(minLevel) || Number.isNaN(maxLevel) || Number.isNaN(maxTemp) || Number.isNaN(maxAmbientTemp)) {
    return "All thresholds must be numbers";
  }
  if (minLevel < 0 || minLevel > 100 || maxLevel < 0 || maxLevel > 100) {
    return "Water level must be between 0 and 100";
  }
  if (minLevel >= maxLevel) {
    return "Min water level must be less than max water level";
  }
  if (maxTemp < 0 || maxTemp > 60) {
    return "Max water temperature must be between 0 and 60";
  }
  if (maxAmbientTemp < 0 || maxAmbientTemp > 60) {
    return "Max ambient temperature must be between 0 and 60";
  }
  return null;
}

function bindEvents() {
  elements.powerToggleBtn.addEventListener("click", () => {
    const action = powerOn ? "OFF" : "ON";
    elements.powerModalTitle.textContent = `Confirm power ${action}`;
    elements.powerModalBody.textContent = `Are you sure you want to turn ${action} the system?`;
    elements.powerModal.classList.remove("hidden");
  });

  elements.powerCancelBtn.addEventListener("click", () => {
    elements.powerModal.classList.add("hidden");
  });

  elements.powerConfirmBtn.addEventListener("click", () => {
    powerOn = !powerOn;
    const desiredState = powerOn ? "ON" : "OFF";
    postSystemControl(desiredState)
      .then(() => {
        elements.powerToggleBtn.textContent = powerOn ? "Power Off" : "Power On";
        setPill(elements.powerStatus, powerOn ? "Powered On" : "Powered Off", powerOn ? "pill--on" : "pill--off");
        elements.powerToggleBtn.classList.toggle("active", !powerOn);
        elements.powerModal.classList.add("hidden");
        showToast(`Power ${desiredState}`);
      })
      .catch(() => {
        powerOn = !powerOn;
        elements.powerModal.classList.add("hidden");
        showToast("Failed to change power state", true);
      });
  });
  elements.simToggle.addEventListener("change", (event) => {
    if (event.target.checked) {
      startSimulation();
    } else {
      stopSimulation();
    }
  });

  elements.dashboardPageBtn.addEventListener("click", () => {
    elements.dashboardPage.classList.remove("hidden");
    elements.recordsPage.classList.add("hidden");
    elements.cameraPage.classList.add("hidden");
    elements.dashboardPageBtn.classList.add("active");
    elements.recordsPageBtn.classList.remove("active");
    elements.cameraPageBtn.classList.remove("active");
  });

  elements.recordsPageBtn.addEventListener("click", () => {
    elements.dashboardPage.classList.add("hidden");
    elements.recordsPage.classList.remove("hidden");
    elements.cameraPage.classList.add("hidden");
    elements.dashboardPageBtn.classList.remove("active");
    elements.recordsPageBtn.classList.add("active");
    elements.cameraPageBtn.classList.remove("active");
  });

  elements.cameraPageBtn.addEventListener("click", () => {
    elements.dashboardPage.classList.add("hidden");
    elements.recordsPage.classList.add("hidden");
    elements.cameraPage.classList.remove("hidden");
    elements.cameraPageBtn.classList.add("active");
    elements.dashboardPageBtn.classList.remove("active");
    elements.recordsPageBtn.classList.remove("active");
  });

  elements.recordsLoadBtn.addEventListener("click", async () => {
    const value = Number(elements.recordsRangeValue.value || 0);
    const unit = elements.recordsRangeUnit.value || "minutes";
    const maxPoints = Number(elements.recordsMaxPoints.value || 1200);
    if (Number.isNaN(value) || value < 0) {
      showToast("Enter a valid range", true);
      return;
    }
    let minutes = value;
    if (unit === "hours") minutes = value * 60;
    if (unit === "days") minutes = value * 60 * 24;
    elements.recordsStatus.textContent = "Loading...";
    try {
      const data = await fetchHistory(minutes, maxPoints);
      renderRecordsTable(data.points || []);
      renderRecordsChart(data.points || []);
      const count = Array.isArray(data.points) ? data.points.length : 0;
      elements.recordsStatus.textContent = count
        ? `Loaded ${count} rows`
        : "Loaded 0 rows (try a larger range)";
    } catch {
      elements.recordsStatus.textContent = "Failed";
      showToast("Failed to load records", true);
    }
  });

  elements.recordsTableBtn.addEventListener("click", () => {
    setRecordsView("table");
  });

  elements.recordsChartBtn.addEventListener("click", () => {
    setRecordsView("chart");
  });

  elements.cameraAlertApplyBtn.addEventListener("click", () => {
    const mildValue = clampInterval(elements.cameraMildInterval.value);
    const criticalValue = clampInterval(elements.cameraCriticalInterval.value);
    const methodValue = elements.cameraAggregation.value;
    cameraAlertConfig.mildMin = mildValue;
    cameraAlertConfig.criticalMin = criticalValue;
    cameraAlertConfig.method = methodValue === "median" ? "median" : methodValue === "mean" ? "mean" : "";
    elements.cameraMildInterval.value = cameraAlertConfig.mildMin ?? "";
    elements.cameraCriticalInterval.value = cameraAlertConfig.criticalMin ?? "";
    if (!cameraAlertConfig.mildMin || !cameraAlertConfig.criticalMin || !cameraAlertConfig.method) {
      showToast("Set warning, critical, and aggregation first", true);
      return;
    }
    cameraAlertRuntime.resetAt = Date.now();
    activityTimeStamps.length = 0;
    activityScoreHistory.length = 0;
    showToast("Camera alert settings applied");
    evaluateCameraAlert(latestActivityScore);
  });

  if (elements.cameraAlertRemoveBtn) {
    elements.cameraAlertRemoveBtn.addEventListener("click", () => {
      elements.cameraAlertRemoveModal.classList.remove("hidden");
    });
  }

  if (elements.cameraAlertRemoveCancelBtn) {
    elements.cameraAlertRemoveCancelBtn.addEventListener("click", () => {
      elements.cameraAlertRemoveModal.classList.add("hidden");
    });
  }

  if (elements.cameraAlertRemoveConfirmBtn) {
    elements.cameraAlertRemoveConfirmBtn.addEventListener("click", () => {
      elements.cameraAlertRemoveModal.classList.add("hidden");
      elements.cameraAlertRemoveModal2.classList.remove("hidden");
    });
  }

  if (elements.cameraAlertRemoveCancelBtn2) {
    elements.cameraAlertRemoveCancelBtn2.addEventListener("click", () => {
      elements.cameraAlertRemoveModal2.classList.add("hidden");
    });
  }

  if (elements.cameraAlertRemoveConfirmBtn2) {
    elements.cameraAlertRemoveConfirmBtn2.addEventListener("click", async () => {
      elements.cameraAlertRemoveModal2.classList.add("hidden");
      cameraAlertConfig.mildMin = null;
      cameraAlertConfig.criticalMin = null;
      cameraAlertConfig.method = "";
      cameraAlertRuntime.resetAt = Date.now();
      elements.cameraMildInterval.value = "";
      elements.cameraCriticalInterval.value = "";
      elements.cameraAggregation.value = "";
      setCameraAlertUi("NORMAL");
      lastCameraAlertState = "NORMAL";
      try {
        await postCameraAlertState("NORMAL");
      } catch {
        // ignore
      }
      showToast("Camera alerts removed");
    });
  }

  elements.cameraAlertCancelBtn.addEventListener("click", () => {
    pendingCameraAlertId = null;
    elements.cameraAlertModal.classList.add("hidden");
  });

  if (elements.cameraAlertConfirmBtn) {
    elements.cameraAlertConfirmBtn.addEventListener("click", async () => {
      const target = cameraAlertEvents.find((event) => event.id === pendingCameraAlertId);
      if (target) {
        target.checked = true;
        pendingCameraAlertId = null;
        elements.cameraAlertModal.classList.add("hidden");
        renderCameraAlertList();
        try {
          await postCameraAlertState("NORMAL");
        } catch {
          // ignore
        }
        setCameraAlertUi("NORMAL");
        lastCameraAlertState = "NORMAL";
        cameraAlertRuntime.resetAt = Date.now();
        showToast("Camera alert checked");
      } else {
        elements.cameraAlertModal.classList.add("hidden");
      }
    });
  }

  if (elements.dashboardAlertCancelBtn) {
    elements.dashboardAlertCancelBtn.addEventListener("click", () => {
      pendingDashboardAlert = { chartKey: null, id: null };
      closeDashboardAlertModals();
    });
  }

  if (elements.dashboardAlertConfirmBtn) {
    elements.dashboardAlertConfirmBtn.addEventListener("click", () => {
      if (elements.dashboardAlertModal) {
        elements.dashboardAlertModal.classList.add("hidden");
      }
      if (elements.dashboardAlertModal2) {
        elements.dashboardAlertModal2.classList.remove("hidden");
      }
    });
  }

  if (elements.dashboardAlertCancelBtn2) {
    elements.dashboardAlertCancelBtn2.addEventListener("click", () => {
      pendingDashboardAlert = { chartKey: null, id: null };
      closeDashboardAlertModals();
    });
  }

  if (elements.dashboardAlertConfirmBtn2) {
    elements.dashboardAlertConfirmBtn2.addEventListener("click", () => {
      const { chartKey, id } = pendingDashboardAlert || {};
      if (!chartKey || !id) {
        closeDashboardAlertModals();
        return;
      }
      const list = getDashboardAlertList(chartKey);
      const target = list.find((alert) => alert.id === id);
      if (target) {
        target.checked = true;
      }
      pendingDashboardAlert = { chartKey: null, id: null };
      closeDashboardAlertModals();
      alertStates[chartKey] = "NORMAL";
      alertRuntime[chartKey].breachStart = Date.now();
      updateCardAlert(chartKey, "NORMAL");
      if (activeChartKey === chartKey) {
        applyOverlayState("NORMAL");
        renderDashboardAlertList();
      }
      updateBuzzerFromAlerts();
      const metricMap = {
        waterLevel: "waterLevel",
        waterTemp: "waterTemp",
        ambientTemp: "ambientTemp",
      };
      const metric = metricMap[chartKey];
      if (metric) {
        postAlertReset([metric]).catch(() => {});
      }
      showToast("Dashboard alert checked");
    });
  }

  // Overlay toggle removed.

  document.querySelectorAll(".chart-card").forEach((card) => {
    card.addEventListener("click", () => {
      const chartKey = card.dataset.chart;
      if (!chartKey) return;
      openChartOverlay(chartKey);
      refreshOverlayChart(chartKey);
    });
  });

  elements.overlayCloseBtn.addEventListener("click", () => {
    closeChartOverlay();
  });

  if (elements.statusSafetyCard) {
    elements.statusSafetyCard.addEventListener("click", () => {
      openSafetyOverlay();
    });
  }

  if (elements.statusOverlayCloseBtn) {
    elements.statusOverlayCloseBtn.addEventListener("click", () => {
      closeSafetyOverlay();
    });
  }

  if (elements.safetyCheckCancelBtn) {
    elements.safetyCheckCancelBtn.addEventListener("click", () => {
      pendingSafetyCheckId = null;
      closeSafetyCheckModals();
    });
  }

  if (elements.safetyCheckConfirmBtn) {
    elements.safetyCheckConfirmBtn.addEventListener("click", () => {
      if (elements.safetyCheckModal) {
        elements.safetyCheckModal.classList.add("hidden");
      }
      if (elements.safetyCheckModal2) {
        elements.safetyCheckModal2.classList.remove("hidden");
      }
    });
  }

  if (elements.safetyCheckCancelBtn2) {
    elements.safetyCheckCancelBtn2.addEventListener("click", () => {
      pendingSafetyCheckId = null;
      closeSafetyCheckModals();
    });
  }

  if (elements.safetyCheckConfirmBtn2) {
    elements.safetyCheckConfirmBtn2.addEventListener("click", () => {
      if (!pendingSafetyCheckId) {
        closeSafetyCheckModals();
        return;
      }
      const target = safetyEvents.find((event) => event.id === pendingSafetyCheckId);
      if (target) {
        target.checked = true;
      }
      pendingSafetyCheckId = null;
      closeSafetyCheckModals();
      updateSafetyCard();
      renderSafetyOverlay();
      showToast("Safety check marked");
    });
  }

  elements.fanAutoBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setFanMode("auto");
    try {
      await postFanMode("AUTO");
      showToast("Fan set to AUTO");
    } catch {
      showToast("Failed to set fan auto", true);
    }
  });

  elements.fanManualBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setFanMode("manual");
    try {
      await postFanMode("MANUAL");
      showToast("Fan set to MANUAL");
    } catch {
      showToast("Failed to set fan manual", true);
    }
  });

  elements.fanOnBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = fanState;
    fanState = "ON";
    pendingToggle.fan = { state: "ON", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postFanState("ON");
      showToast("Fan ON command sent");
    } catch {
      pendingToggle.fan.state = null;
      fanState = prevState;
      applyToggleStates();
      showToast("Failed to send fan ON", true);
    }
  });

  elements.fanOffBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = fanState;
    fanState = "OFF";
    pendingToggle.fan = { state: "OFF", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postFanState("OFF");
      showToast("Fan OFF command sent");
    } catch {
      pendingToggle.fan.state = null;
      fanState = prevState;
      applyToggleStates();
      showToast("Failed to send fan OFF", true);
    }
  });

  elements.buzzerOnBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = buzzerState;
    buzzerState = "ON";
    pendingToggle.buzzer = { state: "ON", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postBuzzerControl("ON");
      showToast("Buzzer ON command sent");
    } catch {
      pendingToggle.buzzer.state = null;
      buzzerState = prevState;
      applyToggleStates();
      showToast("Failed to send buzzer ON", true);
    }
  });

  elements.buzzerAutoBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setBuzzerMode("auto");
    try {
      await postBuzzerMode("AUTO");
      showToast("Buzzer set to AUTO");
    } catch {
      showToast("Failed to set buzzer auto", true);
    }
  });

  elements.buzzerManualBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setBuzzerMode("manual");
    try {
      await postBuzzerMode("MANUAL");
      showToast("Buzzer set to MANUAL");
    } catch {
      showToast("Failed to set buzzer manual", true);
    }
  });

  elements.buzzerOffBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = buzzerState;
    buzzerState = "OFF";
    pendingToggle.buzzer = { state: "OFF", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postBuzzerControl("OFF");
      showToast("Buzzer OFF command sent");
    } catch {
      pendingToggle.buzzer.state = null;
      buzzerState = prevState;
      applyToggleStates();
      showToast("Failed to send buzzer OFF", true);
    }
  });

  elements.buzzerSilenceBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    try {
      await postBuzzerControl("SILENCE");
      showToast("Buzzer silenced");
    } catch {
      showToast("Failed to silence buzzer", true);
    }
  });

  elements.reedAutoBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setReedMode("auto");
    try {
      await postReedMode("AUTO");
      showToast("Reed switch set to AUTO");
    } catch {
      showToast("Failed to set reed switch auto", true);
    }
  });

  elements.reedManualBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setReedMode("manual");
    try {
      await postReedMode("MANUAL");
      showToast("Reed switch set to MANUAL");
    } catch {
      showToast("Failed to set reed switch manual", true);
    }
  });

  elements.reedOnBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = reedState;
    reedState = "ON";
    pendingToggle.reed = { state: "ON", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postReedState("ON");
      showToast("Reed switch ON command sent");
    } catch {
      pendingToggle.reed.state = null;
      reedState = prevState;
      applyToggleStates();
      showToast("Failed to send reed switch ON", true);
    }
  });

  elements.reedOffBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = reedState;
    reedState = "OFF";
    pendingToggle.reed = { state: "OFF", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postReedState("OFF");
      showToast("Reed switch OFF command sent");
    } catch {
      pendingToggle.reed.state = null;
      reedState = prevState;
      applyToggleStates();
      showToast("Failed to send reed switch OFF", true);
    }
  });

  elements.shockAutoBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setShockMode("auto");
    try {
      await postShockMode("AUTO");
      showToast("Shock sensor set to AUTO");
    } catch {
      showToast("Failed to set shock sensor auto", true);
    }
  });

  elements.shockManualBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    setShockMode("manual");
    try {
      await postShockMode("MANUAL");
      showToast("Shock sensor set to MANUAL");
    } catch {
      showToast("Failed to set shock sensor manual", true);
    }
  });

  elements.shockOnBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = shockState;
    shockState = "ON";
    pendingToggle.shock = { state: "ON", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postShockState("ON");
      showToast("Shock sensor ON command sent");
    } catch {
      pendingToggle.shock.state = null;
      shockState = prevState;
      applyToggleStates();
      showToast("Failed to send shock sensor ON", true);
    }
  });

  elements.shockOffBtn.addEventListener("click", async () => {
    if (emergencyStopActive) return;
    const prevState = shockState;
    shockState = "OFF";
    pendingToggle.shock = { state: "OFF", until: Date.now() + TOGGLE_PENDING_MS };
    applyToggleStates();
    try {
      await postShockState("OFF");
      showToast("Shock sensor OFF command sent");
    } catch {
      pendingToggle.shock.state = null;
      shockState = prevState;
      applyToggleStates();
      showToast("Failed to send shock sensor OFF", true);
    }
  });

  const thresholdInputs = [elements.minWaterLevel, elements.maxWaterLevel, elements.maxWaterTemp];
  thresholdInputs.push(elements.maxAmbientTemp);
  thresholdInputs.forEach((input) => {
    input.addEventListener("focus", () => {
      thresholdsEditing = true;
    });
    input.addEventListener("input", () => {
      thresholdsEditing = true;
    });
    input.addEventListener("blur", () => {
      setTimeout(() => {
        const anyFocused = thresholdInputs.some((el) => document.activeElement === el);
        if (!anyFocused) thresholdsEditing = false;
      }, 300);
    });
  });

  elements.thresholdForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (emergencyStopActive) return;

    const minLevel = parseFloat(elements.minWaterLevel.value);
    const maxLevel = parseFloat(elements.maxWaterLevel.value);
    const maxTemp = parseFloat(elements.maxWaterTemp.value);
    const maxAmbientTemp = parseFloat(elements.maxAmbientTemp.value);

    const error = validateThresholds(minLevel, maxLevel, maxTemp, maxAmbientTemp);
    if (error) {
      showToast(error, true);
      return;
    }

    try {
      await postThresholds({
        minWaterLevelPct: minLevel,
        maxWaterLevelPct: maxLevel,
        maxWaterTempC: maxTemp,
        maxAmbientTempC: maxAmbientTemp,
      });
      showToast("Thresholds updated");
      thresholdsEditing = false;
    } catch {
      showToast("Failed to update thresholds", true);
    }
  });

  const applyAlertConfig = async (pushToBackend) => {
    if (!activeChartKey) return;
    const config = alertConfigs[activeChartKey];
    const mildValue = clampInterval(elements.mildInterval.value);
    const criticalValue = clampInterval(elements.criticalInterval.value);
    const methodValue = elements.aggregationMethod.value;
    config.mildMin = mildValue;
    config.criticalMin = criticalValue;
    config.method = methodValue === "median" ? "median" : methodValue === "mean" ? "mean" : "";
    elements.mildInterval.value = config.mildMin ?? "";
    elements.criticalInterval.value = config.criticalMin ?? "";
    alertRuntime[activeChartKey].breachStart = null;
    evaluateAllAlerts();
    if (!pushToBackend) return;
    if (!config.mildMin || !config.criticalMin || !config.method) {
      showToast("Set warning, critical, and aggregation first", true);
      return;
    }
    const payload = {
      ...thresholdsState,
      alertMildMin: config.mildMin,
      alertCriticalMin: config.criticalMin,
      alertAggregation: config.method,
    };
    try {
      await postThresholds(payload);
      showToast("Alert settings updated");
    } catch {
      showToast("Failed to update alert settings", true);
    }
  };

  elements.mildInterval.addEventListener("input", () => applyAlertConfig(false));
  elements.criticalInterval.addEventListener("input", () => applyAlertConfig(false));
  elements.aggregationMethod.addEventListener("change", () => applyAlertConfig(false));
  elements.overlayUpdateBtn.addEventListener("click", () => {
    if (!activeChartKey) return;
    elements.alertConfigModal.classList.remove("hidden");
  });
  elements.alertConfigCancelBtn.addEventListener("click", () => {
    elements.alertConfigModal.classList.add("hidden");
  });
  elements.alertConfigConfirmBtn.addEventListener("click", async () => {
    elements.alertConfigModal.classList.add("hidden");
    await applyAlertConfig(true);
  });

  elements.overlayRemoveBtn.addEventListener("click", () => {
  if (elements.alertRemoveModal) elements.alertRemoveModal.classList.remove("hidden");
  });

  if (elements.alertRemoveCancelBtn) {
    elements.alertRemoveCancelBtn.addEventListener("click", () => {
      elements.alertRemoveModal.classList.add("hidden");
    });
  }

  if (elements.alertRemoveConfirmBtn) {
    elements.alertRemoveConfirmBtn.addEventListener("click", () => {
      elements.alertRemoveModal.classList.add("hidden");
      elements.alertRemoveModal2.classList.remove("hidden");
    });
  }

  if (elements.alertRemoveCancelBtn2) {
    elements.alertRemoveCancelBtn2.addEventListener("click", () => {
      elements.alertRemoveModal2.classList.add("hidden");
    });
  }

  if (elements.alertRemoveConfirmBtn2) {
    elements.alertRemoveConfirmBtn2.addEventListener("click", async () => {
      elements.alertRemoveModal2.classList.add("hidden");
      Object.keys(alertConfigs).forEach((key) => {
        alertConfigs[key] = { mildMin: null, criticalMin: null, method: "" };
        alertRuntime[key].breachStart = null;
        alertStates[key] = "NORMAL";
      });
      elements.mildInterval.value = "";
      elements.criticalInterval.value = "";
      elements.aggregationMethod.value = "";
      setCameraAlertUi("NORMAL");
      lastCameraAlertState = "NORMAL";
      try {
        const payload = {
          ...thresholdsState,
          alertMildMin: null,
          alertCriticalMin: null,
          alertAggregation: null,
        };
        await postThresholds(payload);
        delete thresholdsState.alertMildMin;
        delete thresholdsState.alertCriticalMin;
        delete thresholdsState.alertAggregation;
        showToast("Dashboard alerts removed");
      } catch {
        showToast("Failed to remove dashboard alerts", true);
      }
    });
  }
}

async function getCameraStatus() {
  const res = await fetchWithTimeout(CAMERA_STATUS_URL);
  if (!res.ok) throw new Error("camera status fetch failed");
  return res.json();
}

function startCameraPolling() {
  if (!USE_CAMERA_API) return;
  if (cameraInterval) clearInterval(cameraInterval);
  cameraInterval = setInterval(async () => {
    try {
      const data = await getCameraStatus();
      updateCameraMetrics(data);
    } catch (error) {
      // Ignore transient camera API errors
    }
  }, POLL_CAMERA_MS);
}

function startCameraStream() {
  if (!USE_CAMERA_API) return;
  const bust = `t=${Date.now()}`;
  const overlayFlag = showDetectionOverlay ? "1" : "0";
  elements.cameraFeed.src = `${CAMERA_STREAM_URL}?overlay=${overlayFlag}&${bust}`;
}

function scheduleCameraRetry() {
  if (cameraRetryTimer) return;
  cameraRetryTimer = setTimeout(() => {
    cameraRetryTimer = null;
    startCameraStream();
  }, CAMERA_RETRY_MS);
}

function init() {
  if (window.ChartZoom && window.Chart) {
    Chart.register(window.ChartZoom);
  }
  initCharts();
  bindEvents();
  setRecordsView("table");
  [
    elements.fanOnBtn,
    elements.fanOffBtn,
    elements.buzzerOnBtn,
    elements.buzzerOffBtn,
    elements.reedOnBtn,
    elements.reedOffBtn,
    elements.shockOnBtn,
    elements.shockOffBtn,
  ].forEach((btn) => btn.classList.add("btn--toggle"));
  setFanMode("auto");
  setBuzzerMode("auto");
  setReedMode("auto");
  setShockMode("auto");
  setConnectionState(false);
  setPill(elements.powerStatus, "Powered On", "pill--on");
  if (USE_CAMERA_API) {
    startCameraStream();
  }
  startPolling();
  startCameraPolling();
  updateTopbarHeight();
  window.addEventListener("resize", updateTopbarHeight);
  elements.cameraFeed.addEventListener("load", () => {
    if (!elements.cameraStage) return;
    const w = elements.cameraFeed.naturalWidth;
    const h = elements.cameraFeed.naturalHeight;
    if (w > 0 && h > 0) {
      elements.cameraStage.style.aspectRatio = `${w} / ${h}`;
    }
  });
  elements.cameraFeed.addEventListener("error", () => {
    scheduleCameraRetry();
  });
}

init();
