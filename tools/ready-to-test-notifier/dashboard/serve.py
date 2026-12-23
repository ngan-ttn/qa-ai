"""Serve the local Ready-to-test QC dashboard."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import testcase_report

DASHBOARD_DIR = Path(__file__).resolve().parent
TOOL_DIR = DASHBOARD_DIR.parent
INBOX_PATH = TOOL_DIR / "state" / "inbox.json"
REPO_ROOT = TOOL_DIR.parents[1]
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8765


def empty_inbox() -> dict:
    return {
        "scanned_at": None,
        "dry_run": False,
        "sample": False,
        "ticket_count": 0,
        "connections": {
            "jira": {"configured": False, "skipped": True, "error": None},
            "openproject": {"configured": False, "skipped": True, "error": None},
        },
        "tickets": [],
    }


def read_inbox() -> dict:
    if not INBOX_PATH.is_file():
        return empty_inbox()
    data = json.loads(INBOX_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return empty_inbox()
    tickets = data.get("tickets")
    if not isinstance(tickets, list):
        data["tickets"] = []
    data["ticket_count"] = len(data["tickets"])
    return data


def read_overview(include_samples: bool) -> dict:
    try:
        return testcase_report.overview(testcase_report.discover(REPO_ROOT), include_samples)
    except Exception as exc:
        return {
            "include_samples": include_samples,
            "projects": [],
            "overall": {"name": "Tất cả", "total": 0, "status": [], "bugs": None},
            "skipped": [{"file": "dashboard", "error": str(exc)}],
            "error": f"Không đọc được dữ liệu báo cáo: {exc}",
        }


def read_testcases(selected_id: str | None) -> dict:
    items = testcase_report.discover(REPO_ROOT)
    workbooks = []
    for item in items:
        try:
            summary = testcase_report.summarize(item["path"])
            error = summary.get("error")
            total, has_execution = summary["total"], summary["has_execution"]
        except Exception as exc:  # unreadable or locked workbook
            error, total, has_execution = f"Không đọc được file: {exc}", 0, False
        workbooks.append({
            "id": item["id"], "label": item["label"], "sample": item["sample"],
            "total": total, "has_execution": has_execution, "error": error,
        })
    ids = [w["id"] for w in workbooks]
    chosen = selected_id if selected_id in ids else (ids[0] if ids else None)
    payload = {"workbooks": workbooks, "selected": chosen, "summary": None}
    if chosen:
        item = next(i for i in items if i["id"] == chosen)
        try:
            payload["summary"] = testcase_report.public(testcase_report.summarize(item["path"]))
        except Exception as exc:
            payload["summary"] = {"error": f"Không đọc được file: {exc}"}
        payload["sample"] = item["sample"]
    return payload


SCAN_LOCK = threading.Lock()
SCAN_TIMEOUT_SECONDS = 90


def run_scan() -> dict:
    """Run one full scan now (same as the scheduled job: updates inbox.json and toasts new tickets)."""
    if not SCAN_LOCK.acquire(blocking=False):
        return {"ok": False, "error": "Đang có một lần quét chạy từ nút Làm mới, thử lại sau vài giây."}
    try:
        command = [sys.executable, str(TOOL_DIR / "poll.py"), "--wait", "60"]
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        completed = subprocess.run(
            command, cwd=str(TOOL_DIR), capture_output=True, text=True,
            timeout=SCAN_TIMEOUT_SECONDS, creationflags=flags,
        )
        if completed.returncode != 0:
            return {"ok": False, "error": "Lần quét thất bại, xem state/poll.log."}
        return {"ok": True}
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "Lần quét quá lâu (hơn 90 giây), xem state/poll.log."}
    except OSError as exc:
        return {"ok": False, "error": f"Không chạy được lần quét: {exc}"}
    finally:
        SCAN_LOCK.release()


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DASHBOARD_DIR), **kwargs)

    def end_headers(self) -> None:
        # Local tool: always revalidate so edited CSS/JS show up without a hard refresh.
        if not any(h.lower().startswith(b"cache-control") for h in getattr(self, "_headers_buffer", [])):
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path == "/api/inbox":
            payload = json.dumps(read_inbox(), ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return
        if path == "/api/overview":
            query = parse_qs(urlparse(self.path).query)
            include = (query.get("samples") or ["1"])[0] != "0"
            try:
                payload = json.dumps(read_overview(include), ensure_ascii=False).encode("utf-8")
                self.send_response(200)
            except Exception as exc:
                payload = json.dumps({"error": f"Không đọc được dữ liệu báo cáo: {exc}"}, ensure_ascii=False).encode("utf-8")
                self.send_response(500)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return
        if path == "/api/testcases":
            query = parse_qs(urlparse(self.path).query)
            payload = json.dumps(read_testcases((query.get("file") or [None])[0]), ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        if path == "/":
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path != "/api/scan":
            self.send_response(404)
            self.end_headers()
            return
        result = run_scan()
        payload = json.dumps(result, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), DashboardHandler)
    print(f"Dashboard: http://{args.host}:{args.port}", flush=True)
    print(f"Inbox file: {INBOX_PATH}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Dashboard stopped")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
