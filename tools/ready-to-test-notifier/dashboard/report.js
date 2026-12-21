// Test report by project and requirement (FRS). One FRS = one feature; it may have several test-case files.
const rp = {
  crumbs: document.getElementById("crumbs"),
  projectSelect: document.getElementById("projectSelect"),
  samples: document.getElementById("includeSamples"),
  banner: document.getElementById("reportBanner"),
  empty: document.getElementById("reportEmpty"),
  body: document.getElementById("reportBody"),
  kpis: document.getElementById("kpis"),
  donut: document.getElementById("donut"),
  donutLegend: document.getElementById("donutLegend"),
  bugTotal: document.getElementById("bugTotal"),
  bugSummary: document.getElementById("bugSummary"),
  listTitle: document.getElementById("listTitle"),
  listHint: document.getElementById("listHint"),
  listBody: document.querySelector("#listTable tbody"),
  detail: document.getElementById("detail"),
};

const RP_KEY = "qc-dashboard-report";
const RP_GREY = "#D9D1C3";
const ALL = "__all__";

const rpStored = (() => {
  try {
    return JSON.parse(localStorage.getItem(RP_KEY) || "{}");
  } catch (error) {
    return {};
  }
})();
const rpState = {
  project: rpStored.project || ALL,
  frs: null, // selected requirement name inside the selected project
  samples: rpStored.samples === undefined ? true : Boolean(rpStored.samples),
  data: null,
  detail: null, // { key, loading, error, result }
};
rp.samples.checked = rpState.samples;

function rpEsc(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function rpSave() {
  localStorage.setItem(RP_KEY, JSON.stringify({ project: rpState.project, samples: rpState.samples }));
}

const colorOf = (item) => item.color || RP_GREY;
const countOf = (items, name) => (items.find((item) => item.name === name) || { count: 0 }).count;
const percentOf = (items, name) => (items.find((item) => item.name === name) || { percent: 0 }).percent;
const hasResults = (view) => view.status.some((item) => item.name !== "Chưa ghi" && item.count > 0);

// ---- current scope -------------------------------------------------------

function currentProject() {
  if (rpState.project === ALL) return null;
  return rpState.data.projects.find((p) => p.name === rpState.project) || null;
}

function currentFrs(project) {
  if (!project || !rpState.frs) return null;
  return project.modules.find((m) => m.name === rpState.frs) || null;
}

// ---- rendering -----------------------------------------------------------

function renderCrumbs(project, frs) {
  const parts = [];
  if (!project) {
    parts.push('<span class="crumb current">Tất cả dự án</span>');
  } else {
    parts.push('<button type="button" class="crumb" data-go="all">Tất cả dự án</button>');
    if (!frs) {
      parts.push(`<span class="crumb current">${rpEsc(project.name)}</span>`);
    } else {
      parts.push(`<button type="button" class="crumb" data-go="project">${rpEsc(project.name)}</button>`);
      parts.push(`<span class="crumb current">${rpEsc(frs.name)}</span>`);
    }
  }
  rp.crumbs.innerHTML = parts.join('<span class="crumb-sep">›</span>');
}

function renderProjectSelect() {
  const { projects } = rpState.data;
  if (rpState.project !== ALL && !projects.some((p) => p.name === rpState.project)) rpState.project = ALL;
  rp.projectSelect.innerHTML = [`<option value="${ALL}">Tất cả dự án</option>`]
    .concat(projects.map((p) => `<option value="${rpEsc(p.name)}">${rpEsc(p.name)}</option>`))
    .join("");
  rp.projectSelect.value = rpState.project;
}

function renderKpis(scope) {
  const cards = [`<article class="kpi"><p class="kpi-label">Tổng test case</p><p class="kpi-value">${scope.total}</p></article>`];
  for (const item of scope.status) {
    if (item.name === "Chưa ghi" && item.count === 0) continue;
    cards.push(
      `<article class="kpi" style="border-top-color:${colorOf(item)}">
        <p class="kpi-label">${rpEsc(item.name)}</p>
        <p class="kpi-value">${item.count}</p>
        <p class="kpi-sub">${item.percent}%</p>
      </article>`
    );
  }
  rp.kpis.innerHTML = cards.join("");
}

function renderDonut(scope) {
  const total = scope.total;
  let offset = 25;
  const circles = scope.status
    .filter((item) => item.count > 0)
    .map((item) => {
      const pct = total ? (item.count * 100) / total : 0;
      const circle = `<circle cx="21" cy="21" r="15.9155" fill="none" stroke="${colorOf(item)}" stroke-width="6" stroke-dasharray="${pct} ${100 - pct}" stroke-dashoffset="${offset}"><title>${rpEsc(item.name)}: ${item.count} (${item.percent}%)</title></circle>`;
      offset -= pct;
      return circle;
    })
    .join("");
  rp.donut.innerHTML = `<circle cx="21" cy="21" r="15.9155" fill="none" stroke="#ece7db" stroke-width="6"></circle>${circles}
    <text x="21" y="21.5" text-anchor="middle" class="donut-total">${total}</text>
    <text x="21" y="26.5" text-anchor="middle" class="donut-sub">test case</text>`;
  rp.donutLegend.innerHTML = scope.status
    .filter((item) => item.count > 0 || item.name !== "Chưa ghi")
    .map((item) => `<span class="legend-item"><i style="background:${colorOf(item)}"></i>${rpEsc(item.name)} <strong>${item.count}</strong> <span class="muted">${item.percent}%</span></span>`)
    .join("");
}

function bars(items) {
  const max = Math.max(1, ...items.map((item) => item.count));
  return items
    .map(
      (item) => `<div class="bar-row">
        <span class="bar-name">${rpEsc(item.name)}</span>
        <span class="bar-track"><span class="bar-fill" style="width:${(item.count * 100) / max}%; background:${colorOf(item)}"></span></span>
        <span class="bar-count">${item.count}</span>
      </div>`
    )
    .join("");
}

function renderBugSummary(scope) {
  rp.bugTotal.textContent = String(scope.bugs.total);
  if (!scope.bugs.total) {
    rp.bugSummary.innerHTML = '<p class="muted">Chưa có bug nào được ghi (cột BUG ID trống).</p>';
    return;
  }
  rp.bugSummary.innerHTML = `<div class="bug-cols">
    <div><p class="mini-title">Theo priority</p><div class="bars">${bars(scope.bugs.priority)}</div></div>
    <div><p class="mini-title">Theo status</p><div class="bars">${bars(scope.bugs.status)}</div></div>
  </div>`;
}

function stackBar(view) {
  if (!view.total) return '<span class="stack-track"></span>';
  const segs = view.status
    .filter((item) => item.count > 0)
    .map((item) => `<span class="stack-seg" style="width:${(item.count * 100) / view.total}%; background:${colorOf(item)}" title="${rpEsc(item.name)}: ${item.count}"></span>`)
    .join("");
  return `<span class="stack-track"><span class="stack-fill">${segs}</span></span>`;
}

function renderList(project, frs) {
  const { projects } = rpState.data;
  const rows = project ? project.modules : projects;
  const level = project ? "frs" : "project";
  rp.listTitle.textContent = project ? `Các FRS của dự án ${project.name}` : "Các dự án";
  rp.listHint.textContent = project ? "Bấm một FRS để xem chi tiết bug và file test case." : "Bấm một dự án để xem các FRS của dự án đó.";
  if (!rows.length) {
    rp.listBody.innerHTML = '<tr><td colspan="6" class="muted">Không có dữ liệu.</td></tr>';
    return;
  }
  rp.listBody.innerHTML = rows
    .map((row) => {
      const results = hasResults(row);
      const sub = level === "project"
        ? `${row.modules.length} FRS`
        : row.source
          ? `Nguồn: ${row.source}`
          : "";
      const selected = level === "frs" && frs && frs.name === row.name;
      return `<tr class="clickable${selected ? " selected" : ""}" tabindex="0" data-level="${level}" data-name="${rpEsc(row.name)}">
        <td><strong>${rpEsc(row.name)}</strong>${sub ? `<br><span class="muted">${rpEsc(sub)}</span>` : ""}</td>
        <td class="num">${row.total}</td>
        <td class="bar-col">${stackBar(row)}</td>
        <td class="num">${results ? `${countOf(row.status, "PASS")} <span class="muted">(${percentOf(row.status, "PASS")}%)</span>` : '<span class="muted">-</span>'}</td>
        <td class="num">${results ? countOf(row.status, "FAIL") : '<span class="muted">-</span>'}</td>
        <td class="num">${row.bugs.total}</td>
      </tr>`;
    })
    .join("");
}

function pill(name, items) {
  const match = items.find((item) => item.name === name);
  return `<span class="pill" style="background:${match ? colorOf(match) : RP_GREY}">${rpEsc(name)}</span>`;
}

function renderDetail(frs) {
  if (!frs) {
    rp.detail.hidden = true;
    rp.detail.innerHTML = "";
    return;
  }
  rp.detail.hidden = false;
  const files = frs.files
    .map((f) => `<li>${rpEsc(f.name)} <span class="muted">- ${f.counted}/${f.total} test case được tính</span></li>`)
    .join("");
  let html = `<div class="detail-head">
      <div>
        <h3>${rpEsc(frs.name)}</h3>
        <p class="muted">${frs.source ? `Nguồn FRS: ${rpEsc(frs.source)}` : "Chưa tìm thấy file FRS trong source/"}</p>
      </div>
      <button type="button" class="btn" data-close-detail>Đóng</button>
    </div>
    <p class="mini-title">File test case (${frs.files.length})</p>
    <ul class="plain-list">${files}</ul>`;
  if (frs.duplicates) {
    html += `<p class="banner">${frs.duplicates} dòng trùng Test Case ID giữa các file, chỉ tính một lần (file mới nhất được ưu tiên).</p>`;
  }
  if (!frs.has_execution) {
    html += '<p class="banner">File export chưa có cột Status / BUG ID nên chưa có số liệu thực thi. Export lại bằng workbook mới để có các cột này.</p>';
    rp.detail.innerHTML = html;
    return;
  }
  const state = rpState.detail;
  if (!state || state.loading) {
    html += '<p class="muted">Đang tải danh sách bug...</p>';
  } else if (state.error) {
    html += `<p class="banner">${rpEsc(state.error)}</p>`;
  } else {
    const { bugRows, failRows } = state.result;
    html += '<p class="mini-title">Test case có bug</p>';
    if (!bugRows.length) {
      html += '<p class="muted">Chưa có test case nào ghi BUG ID.</p>';
    } else {
      const body = bugRows
        .map(
          (row) => `<tr>
            <td><strong>${rpEsc(row.test_case_id)}</strong><br><span class="muted">${rpEsc(row.title)}</span></td>
            <td>${pill(row.status, frs.status)}</td>
            <td>${rpEsc(row.bug_id)}</td>
            <td>${pill(row.bug_priority, frs.bugs.priority)}</td>
            <td>${pill(row.bug_status, frs.bugs.status)}</td>
            <td>${rpEsc(row.note)}</td>
          </tr>`
        )
        .join("");
      html += `<div class="table-wrap"><table class="report-table">
        <thead><tr><th>Test case</th><th>Status</th><th>BUG ID</th><th>Priority</th><th>Bug status</th><th>Note</th></tr></thead>
        <tbody>${body}</tbody></table></div>`;
    }
    if (failRows.length) {
      html += `<p class="mini-title">Test case FAIL chưa có BUG ID (${failRows.length})</p><ul class="plain-list">${failRows
        .map((row) => `<li><strong>${rpEsc(row.test_case_id)}</strong> ${rpEsc(row.title)}${row.note ? ` <span class="muted">- ${rpEsc(row.note)}</span>` : ""}</li>`)
        .join("")}</ul>`;
    }
  }
  rp.detail.innerHTML = html;
}

function renderReportBanner(data) {
  const notes = [];
  if (data.include_samples && data.projects.some((p) => p.name === "Mẫu")) {
    notes.push('Đang gồm file mẫu (nhóm "Mẫu"), chưa phải kết quả test thật. Bỏ chọn "Gồm file mẫu" để chỉ xem dự án thật.');
  }
  const noResults = data.projects.filter((p) => !p.has_execution && p.total > 0).map((p) => p.name);
  if (noResults.length) notes.push(`Dự án ${noResults.join(", ")} chưa có cột Status trong file export nên hiện là "Chưa ghi".`);
  const duplicated = data.projects.flatMap((p) => p.modules.filter((m) => m.duplicates).map((m) => `${p.name} / ${m.name}`));
  if (duplicated.length) notes.push(`Có Test Case ID trùng giữa các file của cùng một FRS (chỉ tính một lần): ${duplicated.join(", ")}.`);
  if (data.skipped.length) notes.push(`Không đọc được: ${data.skipped.map((s) => s.file).join(", ")}.`);
  rp.banner.hidden = notes.length === 0;
  rp.banner.textContent = notes.join(" ");
}

function renderReport() {
  const data = rpState.data;
  const hasData = data.projects.length > 0 && data.overall.total > 0;
  rp.empty.hidden = hasData;
  rp.body.hidden = !hasData;
  renderReportBanner(data);
  if (!hasData) {
    rp.crumbs.innerHTML = "";
    rp.projectSelect.innerHTML = "";
    return;
  }
  renderProjectSelect();
  const project = currentProject();
  const frs = currentFrs(project);
  if (rpState.frs && !frs) rpState.frs = null;
  const scope = frs || project || data.overall;
  renderCrumbs(project, frs);
  renderKpis(scope);
  renderDonut(scope);
  renderBugSummary(scope);
  renderList(project, frs);
  renderDetail(frs);
}

// ---- data ----------------------------------------------------------------

async function loadFrsDetail(project, frs) {
  const key = `${project.name}/${frs.name}`;
  rpState.detail = { key, loading: true };
  renderDetail(frs);
  try {
    const bugRows = [];
    const failRows = [];
    const seen = new Set();
    for (const file of frs.files) {
      const response = await fetch(`/api/testcases?file=${encodeURIComponent(file.id)}`, { cache: "no-store" });
      if (!response.ok) throw new Error("Không đọc được chi tiết test case");
      const summary = (await response.json()).summary || {};
      // same rule as the totals: a Test Case ID repeated in an older file is counted once
      for (const row of summary.bug_rows || []) {
        if (!seen.has(row.test_case_id)) bugRows.push(row);
      }
      for (const row of summary.fail_without_bug || []) {
        if (!seen.has(row.test_case_id)) failRows.push(row);
      }
      for (const row of [...(summary.bug_rows || []), ...(summary.fail_without_bug || [])]) seen.add(row.test_case_id);
    }
    if (rpState.detail && rpState.detail.key === key) rpState.detail = { key, result: { bugRows, failRows } };
  } catch (error) {
    if (rpState.detail && rpState.detail.key === key) rpState.detail = { key, error: error.message };
  }
  if (currentFrs(currentProject())?.name === frs.name) renderDetail(currentFrs(currentProject()));
}

async function loadReport() {
  const response = await fetch(`/api/overview?samples=${rpState.samples ? 1 : 0}`, { cache: "no-store" });
  if (!response.ok) throw new Error("Không đọc được dữ liệu báo cáo");
  rpState.data = await response.json();
  renderReport();
}

function showReportError(error) {
  rp.banner.hidden = false;
  rp.banner.textContent = error.message;
}

// ---- events --------------------------------------------------------------

function selectProject(name) {
  rpState.project = name;
  rpState.frs = null;
  rpState.detail = null;
  rpSave();
  renderReport();
}

function selectFrs(name) {
  const project = currentProject();
  if (!project) return;
  if (rpState.frs === name) {
    rpState.frs = null;
    rpState.detail = null;
    renderReport();
    return;
  }
  rpState.frs = name;
  rpState.detail = null;
  renderReport();
  const frs = currentFrs(project);
  if (frs && frs.has_execution) loadFrsDetail(project, frs);
  rp.detail.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

function openRow(row) {
  if (!row) return;
  if (row.dataset.level === "project") selectProject(row.dataset.name);
  else selectFrs(row.dataset.name);
}

rp.listBody.addEventListener("click", (event) => openRow(event.target.closest("tr[data-level]")));
rp.listBody.addEventListener("keydown", (event) => {
  if (event.key === "Enter" || event.key === " ") {
    event.preventDefault();
    openRow(event.target.closest("tr[data-level]"));
  }
});
rp.crumbs.addEventListener("click", (event) => {
  const button = event.target.closest("[data-go]");
  if (!button) return;
  if (button.dataset.go === "all") selectProject(ALL);
  else {
    rpState.frs = null;
    rpState.detail = null;
    renderReport();
  }
});
rp.detail.addEventListener("click", (event) => {
  if (event.target.closest("[data-close-detail]")) {
    rpState.frs = null;
    rpState.detail = null;
    renderReport();
  }
});
rp.projectSelect.addEventListener("change", () => selectProject(rp.projectSelect.value));
rp.samples.addEventListener("change", () => {
  rpState.samples = rp.samples.checked;
  rpSave();
  loadReport().catch(showReportError);
});
document.getElementById("refreshBtn").addEventListener("click", () => {
  loadReport().catch(showReportError);
});

loadReport().catch(showReportError);
setInterval(() => {
  loadReport().catch(() => {});
}, 15000);
