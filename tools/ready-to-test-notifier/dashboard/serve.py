"""Serve the local Ready-to-test QC dashboard."""
from __future__ import annotations

import argparse
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

DASHBOARD_DIR = Path(__file__).resolve().parent
TOOL_DIR = DASHBOARD_DIR.parent
INBOX_PATH = TOOL_DIR / "state" / "inbox.json"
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


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DASHBOARD_DIR), **kwargs)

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
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        if path == "/":
            self.path = "/index.html"
        super().do_GET()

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
