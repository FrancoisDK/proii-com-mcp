/* PRO/II COM MCP — browser client.
   Every action goes through /api, which calls the MCP tools server-side. */

const CATEGORIES = [
  "streams", "components", "thermo", "calculators", "pumps",
  "compressors", "flash_units", "columns", "heat_exchangers", "sequence",
];

const state = {
  runId: null,
  pollTimer: null,
  selectedCategories: new Set(CATEGORIES),
  loggedProgress: new Set(),
  loggedCategories: new Set(),
  loggedWarnings: new Set(),
};

/* ---------------- helpers ---------------- */

const $ = (id) => document.getElementById(id);

function toast(message, kind = "") {
  const host = $("toast-host");
  const el = document.createElement("div");
  el.className = `toast ${kind}`;
  el.textContent = message;
  host.appendChild(el);
  setTimeout(() => {
    el.style.opacity = "0";
    el.style.transition = "opacity .25s";
    setTimeout(() => el.remove(), 260);
  }, 4200);
}

async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const text = await response.text();
  let data;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    data = text;
  }
  if (!response.ok) {
    const detail = data && data.detail ? data.detail : response.statusText;
    throw new Error(detail);
  }
  return data;
}

function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatBytes(bytes) {
  if (bytes == null) return "—";
  const units = ["B", "KB", "MB", "GB"];
  let value = Number(bytes);
  let unit = 0;
  while (value >= 1024 && unit < units.length - 1) {
    value /= 1024;
    unit += 1;
  }
  return `${value.toFixed(unit === 0 ? 0 : 1)} ${units[unit]}`;
}

function formatTime(iso) {
  if (!iso) return "—";
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return iso;
  return date.toLocaleString();
}

function setConnection(status, text) {
  $("conn-dot").className = `dot ${status}`;
  $("conn-text").textContent = text;
}

/* ---------------- navigation ---------------- */

document.querySelectorAll(".nav-item").forEach((button) => {
  button.addEventListener("click", () => {
    document.querySelectorAll(".nav-item").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));
    button.classList.add("active");
    $(`view-${button.dataset.view}`).classList.add("active");
    if (button.dataset.view === "runs") loadRuns();
    if (button.dataset.view === "compare") loadCompare();
    if (button.dataset.view === "tools") loadTools();
  });
});

/* ---------------- extract view ---------------- */

function renderCategoryChips() {
  const host = $("category-chips");
  host.innerHTML = "";
  CATEGORIES.forEach((category) => {
    const label = document.createElement("label");
    label.className = "chip on";
    label.innerHTML = `<input type="checkbox" checked value="${category}">${category.replace(/_/g, " ")}`;
    const input = label.querySelector("input");
    input.addEventListener("change", () => {
      if (input.checked) {
        state.selectedCategories.add(category);
        label.classList.add("on");
      } else {
        state.selectedCategories.delete(category);
        label.classList.remove("on");
      }
    });
    host.appendChild(label);
  });
}

function renderInspect(result) {
  const host = $("inspect-result");
  if (!result) {
    host.innerHTML = "";
    return;
  }
  const files = result.files || {};
  const rows = ["pr1", "pr2", "pr3"].map((key) => {
    const file = files[key] || {};
    const ok = file.exists;
    return `<tr>
      <td class="mono">.${key}</td>
      <td>${ok ? '<span class="badge completed">present</span>' : '<span class="badge failed">missing</span>'}</td>
      <td class="num">${formatBytes(file.size_bytes)}</td>
      <td class="mono" style="color:var(--text-faint)">${escapeHtml(file.path || "")}</td>
    </tr>`;
  }).join("");

  const errors = (result.errors || [])
    .map((error) => `<div class="log-line err"><span class="log-msg">${escapeHtml(error)}</span></div>`)
    .join("");

  const probe = result.com_probe;
  let probeHtml = "";
  if (probe) {
    const ok = probe.readable === true;
    const unknown = probe.readable === null;
    const cls = unknown ? "partial" : ok ? "completed" : "failed";
    const label = unknown ? "not verified" : ok ? "PRO/II opened it" : "PRO/II rejected it";
    probeHtml = `<p class="card-hint" style="margin-top:10px">
      <span class="badge ${cls}">${label}</span>
      <span style="margin-left:8px">${escapeHtml(probe.detail || "")}</span>
    </p>`;
  }

  host.innerHTML = `
    <div class="table-wrap">
      <table>
        <thead><tr><th>File</th><th>Status</th><th>Size</th><th>Path</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
    ${result.complete_triplet
      ? `<p class="card-hint" style="margin-top:10px">Complete triplet · SHA-256 <span class="mono">${escapeHtml((result.fingerprint_sha256 || "").slice(0, 16))}…</span></p>`
      : `<div class="log" style="margin-top:10px">${errors}</div>`}
    ${probeHtml}`;
}

function appendLog(message, kind = "") {
  const log = $("progress-log");
  const line = document.createElement("div");
  line.className = `log-line ${kind}`;
  const time = new Date().toLocaleTimeString();
  line.innerHTML = `<span class="log-time">${time}</span><span class="log-msg">${escapeHtml(message)}</span>`;
  log.appendChild(line);
  log.scrollTop = log.scrollHeight;
}

async function inspectFiles(probeCom = false) {
  const pr1 = $("pr1-path").value.trim();
  if (!pr1) {
    toast("Enter a .pr1 path first", "err");
    return;
  }
  const button = probeCom ? $("btn-verify") : $("btn-inspect");
  const original = button.textContent;
  button.disabled = true;
  button.innerHTML = `<span class="spinner"></span> ${probeCom ? "Verifying" : "Inspecting"}`;
  try {
    const result = await api("/api/inspect", {
      method: "POST",
      body: JSON.stringify({ pr1_path: pr1, probe_com: probeCom }),
    });
    renderInspect(result);
    if (!result.complete_triplet) {
      toast("File triplet is incomplete", "err");
    } else if (probeCom && result.case_readable === false) {
      toast("PRO/II cannot open this case", "err");
    } else if (probeCom) {
      toast("PRO/II opened the case successfully", "ok");
    } else {
      toast("Complete file triplet found", "ok");
    }
  } catch (error) {
    toast(error.message, "err");
  } finally {
    button.disabled = false;
    button.textContent = original;
  }
}

async function startExtraction() {
  const pr1 = $("pr1-path").value.trim();
  if (!pr1) {
    toast("Enter a .pr1 path first", "err");
    return;
  }
  const categories = CATEGORIES.filter((c) => state.selectedCategories.has(c));
  if (!categories.length) {
    toast("Select at least one category", "err");
    return;
  }

  $("progress-card").style.display = "block";
  $("progress-log").innerHTML = "";
  state.loggedProgress.clear();
  state.loggedCategories.clear();
  state.loggedWarnings.clear();
  $("btn-extract").disabled = true;
  $("btn-cancel").disabled = false;
  setConnection("busy", "Extracting");

  try {
    const result = await api("/api/extract", {
      method: "POST",
      body: JSON.stringify({
        pr1_path: pr1,
        categories,
        reuse_existing: $("reuse-existing").checked,
      }),
    });

    state.runId = result.run_id;
    $("progress-badge").className = `badge ${result.reused ? "reused" : "running"}`;
    $("progress-badge").textContent = result.reused ? "reused" : "running";
    appendLog(result.reused
      ? `Reused existing run ${result.run_id.slice(0, 8)} — identical simulation already extracted.`
      : `Started run ${result.run_id.slice(0, 8)} with ${categories.length} categories.`, "ok");

    if (result.reused) {
      finishExtraction("reused");
      return;
    }
    pollStatus();
  } catch (error) {
    appendLog(error.message, "err");
    toast(error.message, "err");
    finishExtraction("failed");
  }
}

function pollStatus() {
  clearTimeout(state.pollTimer);
  if (!state.runId) return;

  state.pollTimer = setTimeout(async () => {
    try {
      const status = await api(`/api/status/${state.runId}`);
      // The server returns the last N progress messages on every poll, so track
      // what has already been rendered to avoid repeating lines.
      (status.progress || []).forEach((message) => {
        if (!state.loggedProgress.has(message)) {
          state.loggedProgress.add(message);
          appendLog(message);
        }
      });
      (status.category_results || []).forEach((entry) => {
        const key = `${entry.category}:${entry.object_count}`;
        if (!state.loggedCategories.has(key)) {
          state.loggedCategories.add(key);
          appendLog(`${entry.category}: ${entry.object_count} objects`, "ok");
        }
      });
      (status.warnings || []).forEach((warning) => {
        const key = `${warning.category}:${warning.message}`;
        if (!state.loggedWarnings.has(key)) {
          state.loggedWarnings.add(key);
          appendLog(`${warning.category}: ${warning.message}`, "warn");
        }
      });

      if (["completed", "partial", "failed", "cancelled"].includes(status.status)) {
        if (status.error) {
          const message = typeof status.error === "string"
            ? status.error
            : status.error.message || JSON.stringify(status.error);
          appendLog(message, "err");
        }
        finishExtraction(status.status);
        return;
      }
      pollStatus();
    } catch (error) {
      appendLog(error.message, "err");
      finishExtraction("failed");
    }
  }, 1500);
}

function finishExtraction(status) {
  clearTimeout(state.pollTimer);
  $("btn-extract").disabled = false;
  $("btn-cancel").disabled = true;
  $("progress-badge").className = `badge ${status}`;
  $("progress-badge").textContent = status;
  setConnection("ok", "Connected");
  if (status === "completed") toast("Extraction completed", "ok");
  if (status === "failed") toast("Extraction failed", "err");
  if (status === "reused") toast("Reused existing run ? data already extracted", "ok");
}

async function cancelExtraction() {
  if (!state.runId) return;
  try {
    await api(`/api/cancel/${state.runId}`, { method: "POST" });
    appendLog("Cancellation requested.", "warn");
  } catch (error) {
    toast(error.message, "err");
  }
}

/* ---------------- runs view ---------------- */

async function loadRuns() {
  const host = $("runs-table");
  host.innerHTML = '<div class="empty">Loading…</div>';
  try {
    const data = await api("/api/runs");
    const runs = data.runs || [];
    if (!runs.length) {
      host.innerHTML = '<div class="empty">No runs yet. Extract a simulation first.</div>';
      return;
    }
    const rows = runs.map((run) => `
      <tr>
        <td><span class="badge ${run.status}">${run.status}</span></td>
        <td class="mono">${escapeHtml(run.source_stem)}</td>
        <td class="num">${run.object_count}</td>
        <td class="num">${run.warning_count}</td>
        <td class="mono" style="color:var(--text-faint)">${escapeHtml(run.run_id.slice(0, 8))}</td>
        <td class="mono" style="color:var(--text-faint)">${formatTime(run.started_at)}</td>
        <td><button class="btn btn-sm btn-danger" data-delete="${escapeHtml(run.run_id)}">Delete</button></td>
      </tr>`).join("");

    host.innerHTML = `
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th>Status</th><th>Case</th><th>Objects</th><th>Warnings</th>
            <th>Run</th><th>Started</th><th></th>
          </tr></thead>
          <tbody>${rows}</tbody>
        </table>
      </div>`;

    host.querySelectorAll("[data-delete]").forEach((button) => {
      button.addEventListener("click", async () => {
        const runId = button.dataset.delete;
        if (!confirm(`Delete run ${runId.slice(0, 8)} and all of its data?`)) return;
        try {
          await api(`/api/runs/${runId}`, { method: "DELETE" });
          toast("Run deleted", "ok");
          loadRuns();
        } catch (error) {
          toast(error.message, "err");
        }
      });
    });
  } catch (error) {
    host.innerHTML = `<div class="empty">${escapeHtml(error.message)}</div>`;
  }
}

async function pruneRuns() {
  if (!confirm("Remove failed runs and superseded duplicates, then compact the database?")) return;
  try {
    const result = await api("/api/prune", { method: "POST" });
    toast(`Removed ${result.removed.failed} failed, ${result.removed.duplicate} duplicate`, "ok");
    loadRuns();
  } catch (error) {
    toast(error.message, "err");
  }
}

/* ---------------- query view ---------------- */

const BADGE_VALUES = new Set([
  "completed", "running", "partial", "failed", "cancelled", "reused",
  "streams", "components", "thermo", "calculators", "pumps", "compressors",
  "flash_units", "columns", "heat_exchangers", "sequence",
  "Total Composition", "Vapor Composition", "Liquid Composition",
  "mol%", "wt%", "LV%",
]);

function renderCell(column, value, columnMax) {
  if (value === null || value === undefined) {
    return '<td class="mono" style="color:var(--text-faint)">null</td>';
  }
  if (typeof value === "number") {
    const isPercent = /percent|pct|%/i.test(column);
    if (isPercent && columnMax > 0 && value >= 0 && value <= 100) {
      const width = Math.max(2, Math.round((value / columnMax) * 100));
      return `<td><div class="cell-bar">
        <div class="cell-bar-track"><div class="cell-bar-fill" style="width:${width}%"></div></div>
        <span class="cell-bar-value">${value.toFixed(1)}</span>
      </div></td>`;
    }
    return `<td class="num">${value}</td>`;
  }
  const text = String(value);
  if (BADGE_VALUES.has(text)) {
    const cls = /^[a-z_]+$/.test(text) ? text : "neutral";
    return `<td><span class="cell-badge ${cls}">${escapeHtml(text)}</span></td>`;
  }
  const shown = text.length > 160 ? text.slice(0, 160) + "\u2026" : text;
  return `<td class="mono">${escapeHtml(shown)}</td>`;
}

function renderTable(columns, rows) {
  if (!rows.length) return '<div class="empty">Query returned no rows.</div>';
  const head = columns
    .map((column) => `<th scope="col">${escapeHtml(column)}</th>`)
    .join("");

  const maxima = {};
  columns.forEach((column) => {
    const values = rows.map((row) => row[column]).filter((v) => typeof v === "number");
    if (values.length) maxima[column] = Math.max(...values);
  });

  const body = rows.map((row) => {
    const cells = columns
      .map((column) => renderCell(column, row[column], maxima[column]))
      .join("");
    return `<tr>${cells}</tr>`;
  }).join("");
  return `<div class="table-wrap"><table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></div>`;
}

async function runQuery() {
  const sql = $("sql-input").value.trim();
  if (!sql) return;
  const button = $("btn-run-query");
  button.disabled = true;
  button.innerHTML = '<span class="spinner"></span> Running';
  try {
    const result = await api("/api/query", {
      method: "POST",
      body: JSON.stringify({ sql, limit: 500 }),
    });
    $("query-result").innerHTML = renderTable(result.columns, result.rows);
    $("query-meta").textContent = `${result.row_count} row${result.row_count === 1 ? "" : "s"}`;
  } catch (error) {
    $("query-result").innerHTML = `<div class="empty" style="color:var(--err)">${escapeHtml(error.message)}</div>`;
    $("query-meta").textContent = "";
  } finally {
    button.disabled = false;
    button.textContent = "Run query";
  }
}


/* ---------------- compare view ---------------- */

const compareState = { runs: [], caseSha: null };

function compareOption(value, label, disabled = false) {
  return `<option value="${escapeHtml(value)}"${disabled ? " disabled" : ""}>${escapeHtml(label)}</option>`;
}

function compareRunLabel(run) {
  return `${formatTime(run.started_at)} \u00b7 ${run.run_id.slice(0, 8)} \u00b7 ${run.object_count} objects`;
}

async function loadCompare() {
  try {
    const data = await api("/api/runs");
    compareState.runs = (data.runs || []).filter((run) => run.status === "completed");
  } catch (error) {
    $("compare-hint").textContent = error.message;
    return;
  }
  renderComparePickers();
}

function renderComparePickers() {
  const byCase = new Map();
  for (const run of compareState.runs) {
    if (!byCase.has(run.source_sha256)) byCase.set(run.source_sha256, []);
    byCase.get(run.source_sha256).push(run);
  }
  // Only cases with at least two runs can be compared.
  const comparable = [...byCase.entries()].filter(([, runs]) => runs.length >= 2);

  const caseSelect = $("compare-case");
  if (!comparable.length) {
    caseSelect.innerHTML = compareOption("", "No case has two completed runs yet");
    $("btn-compare-run").disabled = true;
    $("compare-hint").textContent =
      "Extract the same case twice (for example before and after an input change) to compare them.";
    return;
  }

  caseSelect.innerHTML = comparable
    .map(([sha, runs]) => compareOption(sha, `${runs[0].source_stem} (${runs.length} runs)`))
    .join("");
  compareState.caseSha = comparable[0][0];
  caseSelect.value = compareState.caseSha;
  renderCompareRuns();
}

function renderCompareRuns() {
  const runs = compareState.runs.filter((run) => run.source_sha256 === compareState.caseSha);
  const baseline = $("compare-baseline");
  const candidate = $("compare-candidate");

  // Oldest first, so the natural reading is "baseline is earlier than candidate".
  const ordered = [...runs].sort((a, b) => new Date(a.started_at) - new Date(b.started_at));
  baseline.innerHTML = ordered.map((run) => compareOption(run.run_id, compareRunLabel(run))).join("");
  candidate.innerHTML = ordered.map((run) => compareOption(run.run_id, compareRunLabel(run))).join("");

  baseline.value = ordered[0].run_id;
  candidate.value = ordered[ordered.length - 1].run_id;
  updateCompareButton();
}

function updateCompareButton() {
  const baseline = $("compare-baseline").value;
  const candidate = $("compare-candidate").value;
  $("btn-compare-run").disabled = !baseline || !candidate || baseline === candidate;
  $("compare-hint").textContent =
    baseline && candidate && baseline === candidate
      ? "Pick two different runs."
      : "Choose a case, then a baseline and a candidate run.";
}

function formatDeltaValue(value) {
  if (typeof value === "number") {
    if (Number.isInteger(value)) return String(value);
    return value.toPrecision(6);
  }
  if (value === null) return "null";
  if (value === undefined) return "";
  return String(value);
}

function formatAttributePath(attribute) {
  // Highlight the separators so a long path still reads as a path.
  return escapeHtml(attribute).replace(/\//g, '<span class="sep">/</span>');
}

function formatPercent(percent) {
  if (percent === undefined || percent === null) return "";
  const magnitude = Math.abs(percent);
  const digits = magnitude >= 100 ? 0 : magnitude >= 1 ? 1 : 3;
  return `${percent >= 0 ? "+" : ""}${percent.toFixed(digits)}%`;
}

function statCard(label, value, tone = "") {
  return `<div class="stat"><div class="stat-label">${escapeHtml(label)}</div><div class="stat-value ${tone}">${escapeHtml(String(value))}</div></div>`;
}

function renderCompareSummary(summary) {
  const tone = (count, good) => (count === 0 ? "ok" : good ? "warn" : "bad");
  $("compare-summary").innerHTML = `
    <div class="compare-stats">
      ${statCard("Objects changed", summary.changed_attributes, tone(summary.changed_attributes, true))}
      ${statCard("Attributes added", summary.added_attributes, tone(summary.added_attributes, true))}
      ${statCard("Attributes removed", summary.removed_attributes, tone(summary.removed_attributes, true))}
      ${statCard("Objects added", summary.added_objects, tone(summary.added_objects, true))}
      ${statCard("Objects removed", summary.removed_objects, tone(summary.removed_objects, true))}
      ${statCard("Unchanged", summary.unchanged_attributes, "ok")}
    </div>`;
}

function renderObjectChips(label, objects, kind) {
  if (!objects.length) return "";
  return `<div class="object-list"><span class="hint">${escapeHtml(label)}</span>${objects
    .map((o) => `<span class="object-chip ${kind}">${escapeHtml(o.category)} / ${escapeHtml(o.object)}</span>`)
    .join("")}</div>`;
}

function renderCompareDeltas(result) {
  const host = $("compare-deltas");
  const deltas = result.deltas || [];
  const chips =
    renderObjectChips("Added objects", result.added_objects || [], "added") +
    renderObjectChips("Removed objects", result.removed_objects || [], "removed");

  if (!deltas.length && !chips) {
    host.innerHTML = '<div class="empty">No differences. The two runs are identical.</div>';
    return;
  }

  const rows = deltas.map((delta) => {
    const pct = formatPercent(delta.percent);
    const direction = delta.percent > 0 ? "up" : delta.percent < 0 ? "down" : "";
    return `<tr>
      <td><span class="badge ${delta.kind}">${delta.kind}</span></td>
      <td class="mono">${escapeHtml(delta.object)}<span class="delta-cat">${escapeHtml(delta.category)}</span></td>
      <td class="delta-attr">${formatAttributePath(delta.attribute)}</td>
      <td class="delta-pct ${direction}">${escapeHtml(pct)}</td>
      <td class="delta-val before">${escapeHtml(formatDeltaValue(delta.before))}</td>
      <td class="delta-val after">${escapeHtml(formatDeltaValue(delta.after))}</td>
    </tr>`;
  }).join("");

  host.innerHTML = `
    ${chips}
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th scope="col">Kind</th><th scope="col">Object</th>
          <th scope="col">Attribute</th><th scope="col">Change</th>
          <th scope="col">Baseline</th><th scope="col">Candidate</th>
        </tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>`;

  const note = $("compare-truncated");
  if (result.summary.truncated) {
    note.textContent = `Showing the ${deltas.length} largest of ${result.summary.delta_count} changes.`;
  } else {
    note.textContent = `${result.summary.delta_count} changes, largest first.`;
  }
}

async function runCompare() {
  const baseline = $("compare-baseline").value;
  const candidate = $("compare-candidate").value;
  const category = $("compare-category").value || null;
  $("btn-compare-run").disabled = true;
  $("btn-compare-run").textContent = "Comparing?";
  try {
    const result = await api("/api/compare", {
      method: "POST",
      body: JSON.stringify({ baseline_run_id: baseline, candidate_run_id: candidate, category }),
    });
    $("compare-summary-card").hidden = false;
    $("compare-deltas-card").hidden = false;
    renderCompareSummary(result.summary);
    renderCompareDeltas(result);
  } catch (error) {
    toast(error.message, "err");
  } finally {
    $("btn-compare-run").textContent = "Compare";
    updateCompareButton();
  }
}

function wireCompare() {
  $("btn-compare-refresh").addEventListener("click", loadCompare);
  $("btn-compare-run").addEventListener("click", runCompare);
  $("compare-case").addEventListener("change", (event) => {
    compareState.caseSha = event.target.value;
    renderCompareRuns();
  });
  $("compare-baseline").addEventListener("change", updateCompareButton);
  $("compare-candidate").addEventListener("change", updateCompareButton);
  $("compare-category").innerHTML =
    compareOption("", "All categories") +
    compareOption("streams", "streams") +
    compareOption("columns", "columns") +
    compareOption("flash_units", "flash units") +
    compareOption("heat_exchangers", "heat exchangers") +
    compareOption("compressors", "compressors") +
    compareOption("pumps", "pumps") +
    compareOption("calculators", "calculators") +
    compareOption("components", "components") +
    compareOption("thermo", "thermo") +
    compareOption("sequence", "sequence");
}

/* ---------------- query builder ---------------- */

const builder = {
  catalog: null,
  table: null,
  select: [],
  filters: [],
  sort: [],
  dragField: null,
};

async function loadBuilderCatalog() {
  if (builder.catalog) return builder.catalog;
  builder.catalog = await api("/api/builder/catalog");
  const select = $("builder-table");
  select.innerHTML = builder.catalog.tables
    .map((t) => `<option value="${t.name}">${escapeHtml(t.label)}</option>`)
    .join("");
  select.addEventListener("change", () => setBuilderTable(select.value));
  setBuilderTable(builder.catalog.tables[0].name);
  return builder.catalog;
}

function currentTable() {
  return builder.catalog.tables.find((t) => t.name === builder.table);
}

function setBuilderTable(name) {
  builder.table = name;
  builder.select = [];
  builder.filters = [];
  builder.sort = [];
  const table = currentTable();
  $("builder-table-desc").textContent = table.description;
  renderPalette();
  renderBuilder();
}

function renderPalette() {
  const host = $("builder-fields");
  host.innerHTML = "";
  currentTable().fields.forEach((field) => {
    const el = document.createElement("div");
    el.className = "palette-field";
    el.draggable = true;
    el.dataset.field = field.name;
    el.innerHTML = `<span>${escapeHtml(field.label)}</span><span class="field-type">${field.type}</span>`;
    el.addEventListener("dragstart", (event) => {
      builder.dragField = field.name;
      el.classList.add("dragging");
      event.dataTransfer.effectAllowed = "copy";
      event.dataTransfer.setData("text/plain", field.name);
    });
    el.addEventListener("dragend", () => {
      builder.dragField = null;
      el.classList.remove("dragging");
    });
    // Keyboard path: the field is a real button, so Enter/Space adds it to
    // Select. Drag-and-drop alone would exclude keyboard users entirely.
    el.setAttribute("role", "button");
    el.setAttribute("tabindex", "0");
    el.setAttribute("aria-label", `Add ${field.label} to select`);
    el.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        addFieldTo("select", field.name);
      }
    });
    el.addEventListener("dblclick", () => addFieldTo("select", field.name));
    host.appendChild(el);
  });
}

function fieldMeta(name) {
  return currentTable().fields.find((f) => f.name === name);
}

function addFieldTo(zone, fieldName) {
  if (zone === "select") {
    if (!builder.select.includes(fieldName)) builder.select.push(fieldName);
  } else if (zone === "filter") {
    builder.filters.push({ field: fieldName, operator: "eq", value: "" });
  } else if (zone === "sort") {
    if (!builder.sort.some((s) => s.field === fieldName)) {
      builder.sort.push({ field: fieldName, direction: "asc" });
    }
  }
  renderBuilder();
}

function operatorsFor(type) {
  return builder.catalog.operators.filter((op) => op.types.includes(type));
}

function renderBuilder() {
  // select
  const selectBody = $("drop-select-body");
  selectBody.innerHTML = "";
  builder.select.forEach((fieldName) => {
    const pill = document.createElement("span");
    pill.className = "pill";
    pill.innerHTML = `${escapeHtml(fieldMeta(fieldName).label)}<button class="pill-remove" title="Remove">&times;</button>`;
    pill.querySelector(".pill-remove").addEventListener("click", () => {
      builder.select = builder.select.filter((f) => f !== fieldName);
      renderBuilder();
    });
    selectBody.appendChild(pill);
  });

  // filters
  const filterBody = $("drop-filter-body");
  filterBody.innerHTML = "";
  builder.filters.forEach((filter, index) => {
    const meta = fieldMeta(filter.field);
    const pill = document.createElement("span");
    pill.className = "pill filter-pill";

    const label = document.createElement("span");
    label.textContent = meta.label;

    const opSelect = document.createElement("select");
    opSelect.className = "pill-select";
    operatorsFor(meta.type).forEach((op) => {
      const option = document.createElement("option");
      option.value = op.name;
      option.textContent = op.label;
      if (op.name === filter.operator) option.selected = true;
      opSelect.appendChild(option);
    });
    opSelect.addEventListener("change", () => {
      filter.operator = opSelect.value;
      renderBuilder();
    });

    pill.append(label, opSelect);

    if (!["is_null", "not_null"].includes(filter.operator)) {
      const input = document.createElement("input");
      input.className = "pill-input";
      input.type = meta.type === "number" ? "number" : "text";
      input.value = filter.value ?? "";
      input.placeholder = "value";
      input.addEventListener("input", () => { filter.value = input.value; });
      pill.appendChild(input);
    }

    const remove = document.createElement("button");
    remove.className = "pill-remove";
    remove.innerHTML = "&times;";
    remove.addEventListener("click", () => {
      builder.filters.splice(index, 1);
      renderBuilder();
    });
    pill.appendChild(remove);
    filterBody.appendChild(pill);
  });

  // sort
  const sortBody = $("drop-sort-body");
  sortBody.innerHTML = "";
  builder.sort.forEach((sort, index) => {
    const pill = document.createElement("span");
    pill.className = "pill sort-pill";
    const label = document.createElement("span");
    label.textContent = fieldMeta(sort.field).label;

    const dir = document.createElement("select");
    dir.className = "pill-select";
    ["asc", "desc"].forEach((value) => {
      const option = document.createElement("option");
      option.value = value;
      option.textContent = value === "asc" ? "ascending" : "descending";
      if (sort.direction === value) option.selected = true;
      dir.appendChild(option);
    });
    dir.addEventListener("change", () => { sort.direction = dir.value; });

    const remove = document.createElement("button");
    remove.className = "pill-remove";
    remove.innerHTML = "&times;";
    remove.addEventListener("click", () => {
      builder.sort.splice(index, 1);
      renderBuilder();
    });

    pill.append(label, dir, remove);
    sortBody.appendChild(pill);
  });
}

function builderSpec() {
  const spec = {
    table: builder.table,
    fields: builder.select,
    filters: builder.filters.filter((f) =>
      ["is_null", "not_null"].includes(f.operator) || String(f.value ?? "").length > 0
    ),
    sort: builder.sort,
    limit: Number($("builder-limit").value) || 100,
  };
  if (!spec.fields.length) {
    // Fall back to the first field so the query is still valid.
    spec.fields = [currentTable().fields[0].name];
  }
  return spec;
}

function wireDropzones() {
  document.querySelectorAll(".dropzone").forEach((zone) => {
    zone.addEventListener("dragover", (event) => {
      event.preventDefault();
      zone.classList.add("drag-over");
    });
    zone.addEventListener("dragleave", () => zone.classList.remove("drag-over"));
    zone.addEventListener("drop", (event) => {
      event.preventDefault();
      zone.classList.remove("drag-over");
      const fieldName = event.dataTransfer.getData("text/plain") || builder.dragField;
      if (fieldName) addFieldTo(zone.dataset.accept, fieldName);
    });
  });
}

async function runBuilderQuery() {
  const button = $("btn-builder-run");
  button.disabled = true;
  button.innerHTML = '<span class="spinner"></span> Running';
  try {
    const result = await api("/api/builder/run", {
      method: "POST",
      body: JSON.stringify(builderSpec()),
    });
    $("builder-result-card").style.display = "block";
    $("builder-result").innerHTML = renderTable(result.columns, result.rows);
    $("builder-meta").textContent = `${result.row_count} row${result.row_count === 1 ? "" : "s"}`;
    $("builder-sql").textContent = result.sql;
  } catch (error) {
    $("builder-result-card").style.display = "block";
    $("builder-result").innerHTML = `<div class="empty" style="color:var(--err)">${escapeHtml(error.message)}</div>`;
    $("builder-meta").textContent = "";
  } finally {
    button.disabled = false;
    button.textContent = "Run query";
  }
}

function wireTabs() {
  document.querySelectorAll("#query-tabs .tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      document.querySelectorAll("#query-tabs .tab").forEach((t) => t.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      tab.classList.add("active");
      $(`panel-${tab.dataset.tab}`).classList.add("active");
    });
  });
}

/* ---------------- manuals view ---------------- */

function renderMarkdown(text) {
  // Escape exactly once, at the point each fragment is interpolated into HTML.
  // Nothing from the source text is ever emitted raw.
  const esc = escapeHtml;
  const lines = String(text ?? "").split("\n");
  const out = [];
  let inTable = false;
  let inCode = false;
  let headerDone = false;

  for (const line of lines) {
    if (line.trimStart().startsWith("```")) {
      inCode = !inCode;
      out.push(inCode ? "<pre><code>" : "</code></pre>");
      continue;
    }
    if (inCode) {
      out.push(esc(line));
      continue;
    }
    const isTableRow = line.trim().startsWith("|");
    if (isTableRow && !inTable) {
      inTable = true;
      headerDone = false;
      out.push("<table>");
    } else if (!isTableRow && inTable) {
      inTable = false;
      out.push("</table>");
    }
    if (isTableRow) {
      // A separator row is dashes/colons only; a data row always has content.
      if (/^\|?[\s:|-]+\|?$/.test(line.trim()) && line.includes("-")) continue;
      const cells = line.trim().replace(/^\||\|$/g, "").split("|");
      if (!headerDone) {
        headerDone = true;
        const head = cells.map((c) => `<th scope="col">${esc(c.trim())}</th>`).join("");
        out.push(`<thead><tr>${head}</tr></thead><tbody>`);
      } else {
        out.push(`<tr>${cells.map((c) => `<td>${esc(c.trim())}</td>`).join("")}</tr>`);
      }
      continue;
    }
    if (/^###\s/.test(line)) out.push(`<h3>${esc(line.replace(/^###\s/, ""))}</h3>`);
    else if (/^##\s/.test(line)) out.push(`<h2>${esc(line.replace(/^##\s/, ""))}</h2>`);
    else if (/^#\s/.test(line)) out.push(`<h1>${esc(line.replace(/^#\s/, ""))}</h1>`);
    else if (/^>\s?/.test(line)) out.push(`<blockquote>${esc(line.replace(/^>\s?/, ""))}</blockquote>`);
    else if (line.trim() === "") out.push("");
    else out.push(`<p>${esc(line)}</p>`);
  }
  if (inTable) out.push(headerDone ? "</tbody></table>" : "</table>");
  if (inCode) out.push("</code></pre>");
  return out.join("\n").replace(/`([^`]+)`/g, "<code>$1</code>");
}

async function searchManuals() {
  const query = $("manual-search").value.trim();
  if (!query) return;
  const host = $("manual-results");
  host.innerHTML = '<div class="empty">Searching…</div>';
  try {
    const result = await api(`/api/manuals/search?query=${encodeURIComponent(query)}&limit=8`);
    if (!result.results.length) {
      host.innerHTML = '<div class="empty">No matching sections.</div>';
      return;
    }
    host.innerHTML = result.results.map((hit) => `
      <div class="search-hit" data-manual="${escapeHtml(hit.manual)}" data-section="${escapeHtml(hit.section)}" data-title="${escapeHtml(hit.title)}">
        <div class="search-hit-title">${escapeHtml(hit.title)}</div>
        <div class="search-hit-meta">${escapeHtml(hit.manual)} · pages ${hit.pages[0]}–${hit.pages[1]} · score ${hit.score}</div>
        <div class="search-hit-excerpt">${escapeHtml(hit.excerpt)}</div>
      </div>`).join("");

    host.querySelectorAll(".search-hit").forEach((element) => {
      element.addEventListener("click", () => {
        openManualSection(element.dataset.manual, element.dataset.section, element.dataset.title);
      });
    });
  } catch (error) {
    host.innerHTML = `<div class="empty" style="color:var(--err)">${escapeHtml(error.message)}</div>`;
  }
}

async function openManualSection(manual, section, title) {
  const card = $("manual-viewer-card");
  card.style.display = "block";
  $("manual-viewer-title").textContent = title || section;
  $("manual-viewer").innerHTML = '<div class="empty">Loading…</div>';
  try {
    const result = await api(`/api/manuals/${encodeURIComponent(manual)}/${encodeURIComponent(section)}`);
    $("manual-viewer").innerHTML = renderMarkdown(result.content);
    card.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (error) {
    $("manual-viewer").innerHTML = `<div class="empty" style="color:var(--err)">${escapeHtml(error.message)}</div>`;
  }
}

/* ---------------- tools view ---------------- */

async function loadTools() {
  try {
    const health = await api("/api/health");
    $("mcp-endpoint").textContent = health.mcp_endpoint;
    $("db-path").textContent = health.database_path;

    const tools = await api("/api/tools");
    $("tools-count").textContent = `${tools.tool_count} tools`;
    $("tools-list").innerHTML = `
      <div class="table-wrap">
        <table>
          <thead><tr><th>Tool</th><th>Description</th></tr></thead>
          <tbody>${tools.tools.map((tool) => `
            <tr>
              <td class="mono" style="white-space:nowrap">${escapeHtml(tool.name)}</td>
              <td style="color:var(--text-dim)">${escapeHtml(tool.description || "")}</td>
            </tr>`).join("")}
          </tbody>
        </table>
      </div>`;

    const resources = await api("/api/resources");
    $("resources-count").textContent = `${resources.resource_count} resources`;
    $("resources-list").innerHTML = resources.resources.length
      ? `<div class="table-wrap">
          <table>
            <thead><tr><th>URI</th><th>Name</th></tr></thead>
            <tbody>${resources.resources.map((resource) => `
              <tr>
                <td class="mono">${escapeHtml(resource.uri)}</td>
                <td style="color:var(--text-dim)">${escapeHtml(resource.name || "")}</td>
              </tr>`).join("")}
            </tbody>
          </table>
        </div>`
      : '<div class="empty">No static resources.</div>';
  } catch (error) {
    $("tools-list").innerHTML = `<div class="empty" style="color:var(--err)">${escapeHtml(error.message)}</div>`;
  }
}

/* ---------------- stream lookup ---------------- */

// Each checkbox turns on one conversion. The key is the unit a raw value is
// in, and the value is the unit it is shown in.
const LOOKUP_CONVERSIONS = [
  ["unit-pressure", "kPa", "bar"],
  ["unit-temperature", "K", "C"],
  ["unit-mass", "kg/s", "t/d"],
  ["unit-volume", "m3/s", "m3/h"],
];

function lookupUnits() {
  const units = {};
  for (const [id, from, to] of LOOKUP_CONVERSIONS) {
    if ($(id).checked) units[from] = to;
  }
  return units;
}

function formatLookupNumber(value) {
  if (value == null || Number.isNaN(Number(value))) return "—";
  return Number(value).toPrecision(6).replace(/\.?0+$/, "");
}

function renderLookupRows(rows) {
  if (!rows || !rows.length) return '<div class="empty">No values.</div>';
  const body = rows
    .map(
      (row) => `<tr><td>${escapeHtml(row.label)}</td><td class="num">${formatLookupNumber(row.value)}</td><td>${escapeHtml(row.unit || "")}</td></tr>`
    )
    .join("");
  return `<table class="table"><thead><tr><th>Property</th><th class="num">Value</th><th>Unit</th></tr></thead><tbody>${body}</tbody></table>`;
}

function renderLookupComposition(rows) {
  if (!rows || !rows.length) return "";
  const body = rows
    .map(
      (row) => `<tr><td>${escapeHtml(row.component)}</td><td class="num">${formatLookupNumber(row.mole_fraction)}</td></tr>`
    )
    .join("");
  return `<h3>Composition (mole fraction)</h3><table class="table"><thead><tr><th>Component</th><th class="num">Mole fraction</th></tr></thead><tbody>${body}</tbody></table>`;
}

function renderLookup(result) {
  const overall = {};
  for (const row of result.overall) overall[row.property] = row;
  const headline = [
    ["Temperature", "Temperature"],
    ["Pressure", "Pressure"],
    ["Mass flow", "mass_rate"],
    ["Volume flow (standard)", "std_volume_rate"],
  ]
    .map(([label, key]) => {
      const row = overall[key];
      if (!row) return "";
      return `<div class="lookup-key"><span>${label}</span><strong>${formatLookupNumber(row.value)}</strong><span>${escapeHtml(row.unit || "")}</span></div>`;
    })
    .join("");
  $("lookup-key-values").innerHTML = headline;
  $("lookup-overall").innerHTML = renderLookupRows(result.overall);
  for (const phase of ["total", "vapor", "liquid"]) {
    const target = $(`lookup-phase-${phase}`);
    const data = result.phases[phase];
    target.innerHTML =
      renderLookupRows(data.properties) + renderLookupComposition(data.composition);
  }
}

async function runLookup() {
  const pr1_path = $("lookup-case").value.trim();
  const object_name = $("lookup-stream").value.trim();
  if (!pr1_path || !object_name) {
    toast("Choose a case and a stream.", "err");
    return;
  }
  const button = $("btn-lookup-run");
  button.disabled = true;
  button.textContent = "Reading…";
  try {
    const result = await api("/api/lookup", {
      method: "POST",
      body: JSON.stringify({ pr1_path, action: "stream", object_name, units: lookupUnits() }),
    });
    $("lookup-result-card").hidden = false;
    $("lookup-result-title").textContent = `Stream ${object_name} — ${result.case}`;
    renderLookup(result.result);
  } catch (error) {
    toast(error.message, "err");
  } finally {
    button.disabled = false;
    button.textContent = "Read stream";
  }
}

function wireLookup() {
  $("btn-lookup-run").addEventListener("click", runLookup);
  for (const field of ["lookup-case", "lookup-stream"]) {
    $(field).addEventListener("keydown", (event) => {
      if (event.key === "Enter") runLookup();
    });
  }
}

/* ---------------- boot ---------------- */

async function boot() {
  renderCategoryChips();

  $("btn-inspect").addEventListener("click", () => inspectFiles(false));
  $("btn-verify").addEventListener("click", () => inspectFiles(true));
  $("btn-extract").addEventListener("click", startExtraction);
  $("btn-cancel").addEventListener("click", cancelExtraction);
  $("btn-refresh-runs").addEventListener("click", loadRuns);
  $("btn-prune").addEventListener("click", pruneRuns);
  wireCompare();
  wireLookup();
  $("btn-run-query").addEventListener("click", runQuery);
  wireTabs();
  wireDropzones();
  $("btn-builder-run").addEventListener("click", runBuilderQuery);
  $("btn-builder-clear").addEventListener("click", () => {
    builder.select = [];
    builder.filters = [];
    builder.sort = [];
    renderBuilder();
  });
  loadBuilderCatalog().catch((error) => toast(error.message, "err"));
  $("btn-manual-search").addEventListener("click", searchManuals);
  $("btn-close-manual").addEventListener("click", () => {
    $("manual-viewer-card").style.display = "none";
  });
  $("manual-search").addEventListener("keydown", (event) => {
    if (event.key === "Enter") searchManuals();
  });
  document.querySelectorAll("[data-sql]").forEach((button) => {
    button.addEventListener("click", () => {
      $("sql-input").value = button.dataset.sql;
      runQuery();
    });
  });

  try {
    const health = await api("/api/health");
    setConnection("ok", "Connected");
    $("mcp-endpoint").textContent = health.mcp_endpoint;
    $("db-path").textContent = health.database_path;
  } catch (error) {
    setConnection("err", "Disconnected");
    toast(`Cannot reach server: ${error.message}`, "err");
  }
}

boot();
