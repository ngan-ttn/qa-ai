const ticketCountEl = document.getElementById("ticketCount");
const scannedAtEl = document.getElementById("scannedAt");
const jiraStatusEl = document.getElementById("jiraStatus");
const opStatusEl = document.getElementById("opStatus");
const bannerEl = document.getElementById("banner");
const copyStatusEl = document.getElementById("copyStatus");
const emptyStateEl = document.getElementById("emptyState");
const ticketListEl = document.getElementById("ticketList");
const refreshBtn = document.getElementById("refreshBtn");

function connectionLabel(connection) {
  if (!connection) return "Chưa rõ";
  if (connection.error) return "Lỗi kết nối";
  if (connection.configured) return "Đã có credential";
  return "Chưa điền credential";
}

function formatTime(value) {
  if (!value) return "Chưa có";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return date.toLocaleString("vi-VN");
}

function sourceLabel(source) {
  return source === "openproject" ? "OpenProject" : "Jira";
}

function escapeHtml(value) {
  return String(value || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function fallbackCopy(value) {
  const area = document.createElement("textarea");
  area.value = value;
  area.setAttribute("readonly", "");
  area.style.position = "fixed";
  area.style.left = "-9999px";
  document.body.appendChild(area);
  area.select();
  const copied = document.execCommand("copy");
  area.remove();
  return copied;
}

async function copyText(value, label) {
  let copied = false;
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(value);
      copied = true;
    }
  } catch (error) {
    copied = false;
  }
  if (!copied) {
    copied = fallbackCopy(value);
  }
  copyStatusEl.hidden = false;
  copyStatusEl.textContent = copied
    ? `Đã copy ${label}: ${value}`
    : `Không copy được ${label}. Hãy copy thủ công: ${value}`;
}

function renderTickets(tickets) {
  ticketListEl.innerHTML = "";
  if (!tickets.length) {
    emptyStateEl.hidden = false;
    ticketListEl.hidden = true;
    return;
  }
  emptyStateEl.hidden = true;
  ticketListEl.hidden = false;
  for (const ticket of tickets) {
    const key = ticket.key || ticket.ticket_id || "";
    const url = ticket.url || "";
    const card = document.createElement("article");
    card.className = "ticket-card";
    card.innerHTML = `
      <div class="ticket-main">
        <div class="ticket-top">
          <span class="source">${escapeHtml(sourceLabel(ticket.source))}</span>
          ${ticket.issue_type ? `<span class="issue-type${/bug|defect/i.test(ticket.issue_type) ? " is-bug" : ""}">${escapeHtml(ticket.issue_type)}</span>` : ""}
          <strong>${escapeHtml(key)}</strong>
          <span>${escapeHtml(ticket.status)}</span>
        </div>
        <p class="ticket-title">${escapeHtml(ticket.title)}</p>
        <p class="ticket-meta">Assignee: ${escapeHtml(ticket.assignee)} · Noti lúc: ${escapeHtml(formatTime(ticket.notified_at))}</p>
        <p class="ticket-link"><a href="${escapeHtml(url)}" target="_blank" rel="noreferrer">${escapeHtml(url)}</a></p>
      </div>
      <div class="actions">
        <button type="button" class="copy-btn" data-copy="${escapeHtml(key)}" data-label="ID">Copy ID</button>
        <button type="button" class="copy-btn" data-copy="${escapeHtml(url)}" data-label="link">Copy link</button>
      </div>
    `;
    ticketListEl.appendChild(card);
  }
}

function renderBanner(data) {
  const messages = [];
  if (data.sample) {
    messages.push("Đang hiện dữ liệu mẫu local, chưa phải ticket thật từ Jira/OpenProject.");
  }
  const jira = data.connections?.jira || {};
  const openproject = data.connections?.openproject || {};
  const tickets = Array.isArray(data.tickets) ? data.tickets : [];
  if (!jira.configured && !openproject.configured && tickets.length === 0) {
    messages.push("Chưa điền credential Jira/OpenProject. Dashboard vẫn mở được, inbox sẽ trống cho đến khi job lấy được ticket.");
  }
  if (jira.error) messages.push(jira.error);
  if (openproject.error) messages.push(openproject.error);
  bannerEl.hidden = messages.length === 0;
  bannerEl.textContent = messages.join(" ");
}

async function loadInbox() {
  const response = await fetch("/api/inbox", { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Không đọc được inbox");
  }
  const data = await response.json();
  const tickets = Array.isArray(data.tickets) ? data.tickets : [];
  ticketCountEl.textContent = String(tickets.length);
  document.getElementById("tabTicketCount").textContent = String(tickets.length);
  scannedAtEl.textContent = formatTime(data.scanned_at);
  jiraStatusEl.textContent = connectionLabel(data.connections?.jira);
  opStatusEl.textContent = connectionLabel(data.connections?.openproject);
  renderBanner(data);
  renderTickets(tickets);
}

ticketListEl.addEventListener("click", (event) => {
  const button = event.target.closest(".copy-btn");
  if (!button) return;
  copyText(button.dataset.copy || "", button.dataset.label || "giá trị");
});

// On the inbox tab "Làm mới" scans Jira/OpenProject now, then reloads the list.
// On the report tab it only reloads (report.js handles that tab).
refreshBtn.addEventListener("click", async () => {
  const onInbox = !document.getElementById("viewInbox").hidden;
  const label = refreshBtn.textContent;
  let scanError = "";
  if (onInbox) {
    refreshBtn.disabled = true;
    refreshBtn.textContent = "Đang quét...";
    try {
      const response = await fetch("/api/scan", { method: "POST", cache: "no-store" });
      const result = await response.json();
      if (!result.ok) scanError = result.error || "Lần quét thất bại.";
    } catch (error) {
      scanError = "Không gọi được lần quét: " + error.message;
    }
  }
  try {
    await loadInbox();
    if (scanError) {
      bannerEl.hidden = false;
      bannerEl.textContent = scanError + " Đang hiện kết quả của lần quét trước.";
    }
  } catch (error) {
    bannerEl.hidden = false;
    bannerEl.textContent = error.message;
  } finally {
    refreshBtn.disabled = false;
    refreshBtn.textContent = label;
  }
});

loadInbox().catch((error) => {
  bannerEl.hidden = false;
  bannerEl.textContent = error.message;
});

setInterval(() => {
  loadInbox().catch(() => {});
}, 15000);

// Tabs: ticket inbox / test report
const TAB_KEY = "qc-dashboard-tab";

function showTab(name) {
  const tab = name === "report" ? "report" : "inbox";
  document.getElementById("viewInbox").hidden = tab !== "inbox";
  document.getElementById("viewReport").hidden = tab !== "report";
  document.querySelectorAll(".tab").forEach((button) => {
    const active = button.dataset.tab === tab;
    button.classList.toggle("active", active);
    button.setAttribute("aria-selected", String(active));
  });
  localStorage.setItem(TAB_KEY, tab);
}

document.querySelectorAll(".tab").forEach((button) => button.addEventListener("click", () => showTab(button.dataset.tab)));
showTab(localStorage.getItem(TAB_KEY));
