"""Poll Jira and OpenProject for Ready-to-test tickets assigned to a QC and toast once."""
from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Some antivirus tools set SSLKEYLOGFILE to a path Python cannot open, which breaks every HTTPS call.
os.environ.pop("SSLKEYLOGFILE", None)

TOOL_DIR = Path(__file__).resolve().parent
STATE_DIR = TOOL_DIR / "state"
STATE_PATH = STATE_DIR / "notified.json"
INBOX_PATH = STATE_DIR / "inbox.json"
LOG_PATH = STATE_DIR / "poll.log"
LOCK_PATH = STATE_DIR / "scan.lock"
LOCK_STALE_SECONDS = 180  # a lock older than this is treated as left over from a crashed scan
CONFIG_PATH = TOOL_DIR / "config.json"
CONFIG_EXAMPLE_PATH = TOOL_DIR / "config.example.json"
ENV_PATH = TOOL_DIR / ".env"
USER_AGENT = "qa-ai-ready-to-test-notifier/1.0"


@dataclass(frozen=True)
class Ticket:
    source: str
    ticket_id: str
    key: str
    title: str
    status: str
    assignee: str
    url: str
    issue_type: str = ""

    @property
    def state_key(self) -> str:
        return f"{self.source}:{self.ticket_id}"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def log(message: str) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    line = f"{utc_now()} {message}"
    print(line)
    with LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def load_dotenv(path: Path) -> None:
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        os.environ.setdefault(key, value)


def load_config() -> dict[str, Any]:
    path = CONFIG_PATH if CONFIG_PATH.is_file() else CONFIG_EXAMPLE_PATH
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return data


def env(name: str, default: str = "") -> str:
    return os.environ.get(name, default).strip()


def http_json(
    url: str,
    *,
    headers: dict[str, str],
    method: str = "GET",
    body: dict[str, Any] | None = None,
) -> Any:
    payload = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=payload, method=method)
    request.add_header("Accept", "application/json")
    request.add_header("User-Agent", USER_AGENT)
    if payload is not None:
        request.add_header("Content-Type", "application/json")
    for key, value in headers.items():
        request.add_header(key, value)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} for {url}: {detail[:500]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Request failed for {url}: {exc.reason}") from exc


def basic_auth(username: str, password: str) -> str:
    token = base64.b64encode(f"{username}:{password}".encode("utf-8")).decode("ascii")
    return f"Basic {token}"


def normalize_base(url: str) -> str:
    return url.rstrip("/")


def names_match(actual: str, expected: str) -> bool:
    return " ".join(actual.split()).casefold() == " ".join(expected.split()).casefold()


def jira_headers() -> dict[str, str]:
    token = env("JIRA_API_TOKEN")
    mode = env("JIRA_AUTH_MODE", "cloud").lower()
    if mode == "pat":
        return {"Authorization": f"Bearer {token}"}
    email = env("JIRA_EMAIL")
    return {"Authorization": basic_auth(email, token)}


def jira_base(config: dict[str, Any]) -> str:
    return normalize_base(env("JIRA_BASE_URL") or str(config.get("jira", {}).get("base_url") or ""))


def openproject_base(config: dict[str, Any]) -> str:
    return normalize_base(
        env("OPENPROJECT_BASE_URL") or str(config.get("openproject", {}).get("base_url") or "")
    )


def resolve_jira_assignee(base: str, assignee_name: str) -> str:
    headers = jira_headers()
    myself = None
    for path in ("/rest/api/3/myself", "/rest/api/2/myself"):
        try:
            myself = http_json(f"{base}{path}", headers=headers)
            break
        except RuntimeError:
            continue
    if isinstance(myself, dict) and names_match(str(myself.get("displayName") or ""), assignee_name):
        return str(myself.get("accountId") or myself.get("name") or myself.get("key") or "")

    query = urllib.parse.quote(assignee_name)
    candidates: list[dict[str, Any]] = []
    for path in (
        f"/rest/api/3/user/search?query={query}",
        f"/rest/api/2/user/search?username={query}",
        f"/rest/api/2/user/search?query={query}",
    ):
        try:
            result = http_json(f"{base}{path}", headers=headers)
        except RuntimeError:
            continue
        if isinstance(result, list):
            candidates = [item for item in result if isinstance(item, dict)]
            if candidates:
                break
    exact = [
        item
        for item in candidates
        if names_match(str(item.get("displayName") or item.get("name") or ""), assignee_name)
    ]
    chosen = exact[0] if exact else (candidates[0] if len(candidates) == 1 else None)
    if not chosen:
        raise RuntimeError(f"Could not resolve Jira assignee '{assignee_name}'")
    return str(chosen.get("accountId") or chosen.get("name") or chosen.get("key") or "")


def fetch_jira_tickets(config: dict[str, Any], status_name: str, assignee_name: str) -> list[Ticket]:
    base = jira_base(config)
    if not base or not env("JIRA_API_TOKEN"):
        raise RuntimeError("Jira is enabled but JIRA_BASE_URL or JIRA_API_TOKEN is missing")
    if env("JIRA_AUTH_MODE", "cloud").lower() != "pat" and not env("JIRA_EMAIL"):
        raise RuntimeError("Jira Cloud auth requires JIRA_EMAIL")

    assignee_ref = resolve_jira_assignee(base, assignee_name)
    if not assignee_ref:
        raise RuntimeError(f"Jira assignee '{assignee_name}' resolved to an empty id")
    jql = f'status = "{status_name}" AND assignee = "{assignee_ref}" ORDER BY updated DESC'
    headers = jira_headers()
    tickets: list[Ticket] = []
    next_token = ""
    start_at = 0
    while True:
        issues: list[Any] = []
        used_legacy = False
        try:
            body: dict[str, Any] = {
                "jql": jql,
                "maxResults": 50,
                "fields": ["summary", "status", "assignee", "issuetype"],
            }
            if next_token:
                body["nextPageToken"] = next_token
            payload = http_json(
                f"{base}/rest/api/3/search/jql",
                headers=headers,
                method="POST",
                body=body,
            )
            issues = payload.get("issues") or []
            next_token = str(payload.get("nextPageToken") or "")
        except RuntimeError:
            used_legacy = True
            query = urllib.parse.urlencode(
                {
                    "jql": jql,
                    "startAt": start_at,
                    "maxResults": 50,
                    "fields": "summary,status,assignee,issuetype",
                }
            )
            payload = None
            last_error: Exception | None = None
            for path in ("/rest/api/3/search", "/rest/api/2/search"):
                try:
                    payload = http_json(f"{base}{path}?{query}", headers=headers)
                    break
                except RuntimeError as exc:
                    last_error = exc
            if payload is None:
                raise RuntimeError(str(last_error) if last_error else "Jira search failed")
            issues = payload.get("issues") or []

        for issue in issues:
            if not isinstance(issue, dict):
                continue
            fields = issue.get("fields") or {}
            status = ((fields.get("status") or {}).get("name")) or status_name
            assignee = ((fields.get("assignee") or {}).get("displayName")) or assignee_name
            key = str(issue.get("key") or issue.get("id") or "")
            tickets.append(
                Ticket(
                    source="jira",
                    ticket_id=str(issue.get("id") or key),
                    key=key,
                    title=str(fields.get("summary") or ""),
                    status=str(status),
                    assignee=str(assignee),
                    url=f"{base}/browse/{key}",
                    issue_type=str((fields.get("issuetype") or {}).get("name") or ""),
                )
            )

        if used_legacy:
            start_at += len(issues)
            total = int(payload.get("total") or 0)
            if start_at >= total or not issues:
                break
        elif not next_token:
            break
    return tickets


def openproject_headers() -> dict[str, str]:
    return {"Authorization": basic_auth("apikey", env("OPENPROJECT_API_KEY"))}


def openproject_collection(base: str, path: str) -> list[dict[str, Any]]:
    headers = openproject_headers()
    items: list[dict[str, Any]] = []
    offset = 1
    while True:
        separator = "&" if "?" in path else "?"
        url = f"{base}{path}{separator}offset={offset}&pageSize=100"
        payload = http_json(url, headers=headers)
        embedded = payload.get("_embedded") or {}
        elements = embedded.get("elements") or []
        page = [item for item in elements if isinstance(item, dict)]
        items.extend(page)
        total = int(payload.get("total") or 0)
        if not page or len(items) >= total:
            break
        offset += 1
    return items


def resolve_openproject_id(items: list[dict[str, Any]], expected_name: str, label: str) -> str:
    exact = [item for item in items if names_match(str(item.get("name") or ""), expected_name)]
    chosen = exact[0] if exact else None
    if chosen is None:
        raise RuntimeError(f"Could not resolve OpenProject {label} '{expected_name}'")
    return str(chosen.get("id") or "")


def fetch_openproject_tickets(
    config: dict[str, Any], status_name: str, assignee_name: str
) -> list[Ticket]:
    base = openproject_base(config)
    if not base or not env("OPENPROJECT_API_KEY"):
        raise RuntimeError("OpenProject is enabled but OPENPROJECT_BASE_URL or OPENPROJECT_API_KEY is missing")

    status_id = resolve_openproject_id(
        openproject_collection(base, "/api/v3/statuses"),
        status_name,
        "status",
    )
    user_filter = urllib.parse.quote(
        json.dumps([{"name": {"operator": "~", "values": [assignee_name]}}])
    )
    users = openproject_collection(base, f"/api/v3/users?filters={user_filter}")
    if not users:
        users = openproject_collection(base, "/api/v3/users")
    assignee_id = resolve_openproject_id(users, assignee_name, "assignee")

    filters = urllib.parse.quote(
        json.dumps(
            [
                {"status": {"operator": "=", "values": [status_id]}},
                {"assignee": {"operator": "=", "values": [assignee_id]}},
            ]
        )
    )
    work_packages = openproject_collection(base, f"/api/v3/work_packages?filters={filters}")
    tickets: list[Ticket] = []
    for item in work_packages:
        ticket_id = str(item.get("id") or "")
        links = item.get("_links") or {}
        status = ((links.get("status") or {}).get("title")) or status_name
        assignee = ((links.get("assignee") or {}).get("title")) or assignee_name
        tickets.append(
            Ticket(
                source="openproject",
                ticket_id=ticket_id,
                key=f"OP-{ticket_id}",
                title=str(item.get("subject") or ""),
                status=str(status),
                assignee=str(assignee),
                url=f"{base}/work_packages/{ticket_id}",
                issue_type=str((links.get("type") or {}).get("title") or ""),
            )
        )
    return tickets


def load_state() -> dict[str, Any]:
    if not STATE_PATH.is_file():
        return {"initialized": False, "notified": {}}
    data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {"initialized": False, "notified": {}}
    notified = data.get("notified")
    if not isinstance(notified, dict):
        notified = {}
    return {"initialized": bool(data.get("initialized")), "notified": notified}


def save_state(state: dict[str, Any]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def connection_status(config: dict[str, Any], skipped: list[str], errors: list[str]) -> dict[str, Any]:
    error_map = {
        "jira": next((item for item in errors if item.startswith("Jira:")), None),
        "openproject": next((item for item in errors if item.startswith("OpenProject:")), None),
    }
    return {
        "jira": {
            "configured": jira_configured(config),
            "skipped": "Jira" in skipped,
            "error": error_map["jira"],
        },
        "openproject": {
            "configured": openproject_configured(config),
            "skipped": "OpenProject" in skipped,
            "error": error_map["openproject"],
        },
    }


def ticket_record(ticket: Ticket, notified_at: str) -> dict[str, Any]:
    return {
        "source": ticket.source,
        "ticket_id": ticket.ticket_id,
        "key": ticket.key,
        "title": ticket.title,
        "status": ticket.status,
        "assignee": ticket.assignee,
        "url": ticket.url,
        "issue_type": ticket.issue_type,
        "notified_at": notified_at,
    }


def save_inbox(
    *,
    tickets: list[Ticket],
    notified: dict[str, Any],
    config: dict[str, Any],
    skipped: list[str],
    errors: list[str],
    dry_run: bool,
    sample: bool = False,
) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    records = []
    for ticket in tickets:
        previous = notified.get(ticket.state_key) or {}
        notified_at = str(previous.get("notified_at") or utc_now())
        records.append(ticket_record(ticket, notified_at))
    payload = {
        "scanned_at": utc_now(),
        "dry_run": dry_run,
        "sample": sample,
        "ticket_count": len(records),
        "connections": connection_status(config, skipped, errors),
        "tickets": records,
    }
    INBOX_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sample_tickets() -> list[Ticket]:
    return [
        Ticket(
            source="jira",
            ticket_id="10001",
            key="QA-101",
            title="Sample Jira task ready for QC verification",
            status="Ready to test",
            assignee="Ngan Nguyen",
            url="https://jira.example.local/browse/QA-101",
            issue_type="Task",
        ),
        Ticket(
            source="openproject",
            ticket_id="45",
            key="OP-45",
            title="Sample OpenProject bug ready for QC verification",
            status="Ready to test",
            assignee="Ngan Nguyen",
            url="https://openproject.example.local/work_packages/45",
            issue_type="Bug",
        ),
    ]


def xml_escape(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def toast(title: str, body: str) -> None:
    title_ps = xml_escape(title)
    body_ps = xml_escape(body)
    script = f"""
$ErrorActionPreference = 'Stop'
[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null
$xml = New-Object Windows.Data.Xml.Dom.XmlDocument
$xml.LoadXml(@"
<toast>
  <visual>
    <binding template='ToastGeneric'>
      <text>{title_ps}</text>
      <text>{body_ps}</text>
    </binding>
  </visual>
</toast>
"@)
$toast = [Windows.UI.Notifications.ToastNotification]::new($xml)
$appId = '{{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}}\\WindowsPowerShell\\v1.0\\powershell.exe'
[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($appId).Show($toast)
"""
    completed = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
        # pythonw.exe has no console/stdin: give the child a null stdin and no console window
        stdin=subprocess.DEVNULL,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "toast failed").strip()
        raise RuntimeError(detail)


def notify_tickets(tickets: list[Ticket], *, dry_run: bool) -> None:
    if not tickets:
        return
    if len(tickets) == 1:
        ticket = tickets[0]
        title = f"Ready to test: {ticket.key}"
        body = f"{ticket.title} | {ticket.assignee} | {ticket.url}"
        log(f"NOTIFY {ticket.state_key} {ticket.key} {ticket.title}")
        if not dry_run:
            toast(title, body)
        return

    keys = ", ".join(ticket.key for ticket in tickets[:8])
    extra = "" if len(tickets) <= 8 else f" (+{len(tickets) - 8} more)"
    title = f"{len(tickets)} tickets Ready to test"
    body = f"{keys}{extra}"
    for ticket in tickets:
        log(f"NOTIFY {ticket.state_key} {ticket.key} {ticket.title}")
    if not dry_run:
        toast(title, body)
        for ticket in tickets:
            toast(f"Ready to test: {ticket.key}", f"{ticket.title} | {ticket.url}")


def jira_configured(config: dict[str, Any]) -> bool:
    jira_cfg = config.get("jira") or {}
    if not jira_cfg.get("enabled", True):
        return False
    base = jira_base(config)
    token = env("JIRA_API_TOKEN")
    mode = env("JIRA_AUTH_MODE", str(jira_cfg.get("auth_mode") or "cloud")).lower()
    if not base or not token:
        return False
    if mode != "pat" and not env("JIRA_EMAIL"):
        return False
    return True


def openproject_configured(config: dict[str, Any]) -> bool:
    op_cfg = config.get("openproject") or {}
    if not op_cfg.get("enabled", True):
        return False
    return bool(openproject_base(config) and env("OPENPROJECT_API_KEY"))


def collect_tickets(config: dict[str, Any]) -> tuple[list[Ticket], list[str], list[str]]:
    status_name = str(config.get("status_name") or "Ready to test")
    assignee_name = str(config.get("assignee_name") or "Ngan Nguyen")
    tickets: list[Ticket] = []
    errors: list[str] = []
    skipped: list[str] = []

    jira_cfg = config.get("jira") or {}
    if jira_cfg.get("enabled", True):
        if not jira_configured(config):
            skipped.append("Jira")
        else:
            try:
                tickets.extend(fetch_jira_tickets(config, status_name, assignee_name))
            except Exception as exc:  # noqa: BLE001 - keep the other tracker running
                errors.append(f"Jira: {exc}")
    else:
        skipped.append("Jira")

    op_cfg = config.get("openproject") or {}
    if op_cfg.get("enabled", True):
        if not openproject_configured(config):
            skipped.append("OpenProject")
        else:
            try:
                tickets.extend(fetch_openproject_tickets(config, status_name, assignee_name))
            except Exception as exc:  # noqa: BLE001
                errors.append(f"OpenProject: {exc}")
    else:
        skipped.append("OpenProject")
    return tickets, errors, skipped


def run(*, dry_run: bool, test_notify: bool, sample: bool) -> int:
    load_dotenv(ENV_PATH)
    if test_notify:
        toast("Ready to test notifier", "Windows toast is working.")
        log("TEST_NOTIFY sent")
        return 0

    config = load_config()
    if sample:
        tickets = sample_tickets()
        errors: list[str] = []
        skipped: list[str] = []
        log("SAMPLE inbox with 2 local tickets; tracker APIs were not called")
    else:
        tickets, errors, skipped = collect_tickets(config)
        for name in skipped:
            log(f"SKIP {name}: URL/key not filled yet")
        for error in errors:
            log(f"ERROR {error}")

    current_keys = {ticket.state_key: ticket for ticket in tickets}
    state = load_state()
    notified: dict[str, Any] = dict(state.get("notified") or {})
    first_run = not state.get("initialized")
    notify_on_first_run = bool(config.get("notify_on_first_run", True))

    new_tickets = [
        ticket
        for key, ticket in current_keys.items()
        if key not in notified
    ]
    if first_run and not notify_on_first_run:
        new_tickets = []

    if not sample and skipped and not tickets and not errors and len(skipped) == 2:
        log("WAIT credentials missing for Jira and OpenProject; fill .env later")
        save_inbox(
            tickets=[],
            notified=notified,
            config=config,
            skipped=skipped,
            errors=errors,
            dry_run=dry_run,
        )
        return 0

    log(
        f"SCAN matched={len(tickets)} new={len(new_tickets)} "
        f"skipped={len(skipped)} jira_or_op_errors={len(errors)} dry_run={dry_run} sample={sample}"
    )

    if new_tickets and not sample:
        notify_tickets(new_tickets, dry_run=dry_run)

    next_notified = {
        key: notified.get(key)
        or {
            "source": ticket.source,
            "ticket_id": ticket.ticket_id,
            "key": ticket.key,
            "title": ticket.title,
            "status": ticket.status,
            "assignee": ticket.assignee,
            "url": ticket.url,
            "issue_type": ticket.issue_type,
            "notified_at": utc_now(),
        }
        for key, ticket in current_keys.items()
    }
    save_inbox(
        tickets=tickets,
        notified=next_notified,
        config=config,
        skipped=skipped,
        errors=errors,
        dry_run=dry_run,
        sample=sample,
    )

    if not dry_run and not sample:
        save_state({"initialized": True, "notified": next_notified})

    return 1 if errors and not tickets else 0


def acquire_lock(wait_seconds: float) -> bool:
    """Only one scan at a time (scheduled job and dashboard refresh share notified.json)."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    deadline = time.time() + wait_seconds
    while True:
        try:
            fd = os.open(str(LOCK_PATH), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode("ascii"))
            os.close(fd)
            return True
        except FileExistsError:
            try:
                if time.time() - LOCK_PATH.stat().st_mtime > LOCK_STALE_SECONDS:
                    LOCK_PATH.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            if time.time() >= deadline:
                return False
            time.sleep(0.5)


def release_lock() -> None:
    try:
        LOCK_PATH.unlink(missing_ok=True)
    except OSError:
        pass


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Scan and log without toast or notified-state updates")
    parser.add_argument("--test-notify", action="store_true", help="Send a sample Windows toast and exit")
    parser.add_argument("--sample", action="store_true", help="Write a local 2-ticket sample inbox for dashboard checks")
    parser.add_argument("--wait", type=float, default=0, help="Seconds to wait when another scan is running (default: skip)")
    args = parser.parse_args()
    if args.test_notify:
        try:
            return run(dry_run=args.dry_run, test_notify=True, sample=args.sample)
        except Exception as exc:  # noqa: BLE001
            log(f"ERROR {exc}")
            return 1
    if not acquire_lock(args.wait):
        log("SKIP another scan is already running")
        return 0
    try:
        return run(dry_run=args.dry_run, test_notify=False, sample=args.sample)
    except Exception as exc:  # noqa: BLE001
        log(f"ERROR {exc}")
        return 1
    finally:
        release_lock()


if __name__ == "__main__":
    raise SystemExit(main())
