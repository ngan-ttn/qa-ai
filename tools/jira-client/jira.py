"""Small Jira Cloud client for QA-AI agents (stdlib only).

Used when no Atlassian MCP tool is available. Reads credentials from the notifier's .env
(JIRA_EMAIL, JIRA_API_TOKEN, JIRA_AUTH_MODE) and the base URL from JIRA_BASE_URL or the
notifier's config.json. Never prints credentials.

Read commands run immediately. Write commands (create, comment, attach, transition) only
print the request (dry run) unless --yes is passed, so filing is always an explicit step.
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any

# Some antivirus tools set SSLKEYLOGFILE to a path Python cannot open, which breaks every HTTPS call.
os.environ.pop("SSLKEYLOGFILE", None)

TOOL_DIR = Path(__file__).resolve().parent
NOTIFIER_DIR = TOOL_DIR.parent / "ready-to-test-notifier"
ENV_PATH = Path(os.environ.get("JIRA_ENV_FILE") or NOTIFIER_DIR / ".env")
CONFIG_PATH = NOTIFIER_DIR / "config.json"
USER_AGENT = "qa-ai-jira-client/1.0"

# Bug priority used by QA-AI -> Jira priority name (project decision, see PENDING.md).
PRIORITY_MAP = {"Critical": "Highest", "High": "High", "Medium": "Medium", "Low": "Low"}
COLORS = {"green": "#00875A", "red": "#DE350B", "yellow": "#FF991F"}


class JiraError(Exception):
    pass


# ---------------------------------------------------------------- config / http

def load_env() -> None:
    if not ENV_PATH.is_file():
        return
    for raw in ENV_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("'").strip('"'))


def base_url() -> str:
    url = os.environ.get("JIRA_BASE_URL", "").strip()
    if not url and CONFIG_PATH.is_file():
        url = str(json.loads(CONFIG_PATH.read_text(encoding="utf-8")).get("jira", {}).get("base_url") or "")
    if not url:
        raise JiraError("Jira base URL missing: set JIRA_BASE_URL or jira.base_url in the notifier config.json")
    return url.rstrip("/")


def auth_header() -> str:
    token = os.environ.get("JIRA_API_TOKEN", "").strip()
    if not token:
        raise JiraError(f"JIRA_API_TOKEN missing (expected in {ENV_PATH})")
    if os.environ.get("JIRA_AUTH_MODE", "cloud").strip().lower() == "pat":
        return f"Bearer {token}"
    email = os.environ.get("JIRA_EMAIL", "").strip()
    if not email:
        raise JiraError(f"JIRA_EMAIL missing (expected in {ENV_PATH})")
    return "Basic " + base64.b64encode(f"{email}:{token}".encode()).decode("ascii")


def request(method: str, path: str, body: Any = None, *, raw: bytes | None = None, headers: dict | None = None) -> Any:
    url = path if path.startswith("http") else f"{base_url()}{path}"
    data = raw if raw is not None else (None if body is None else json.dumps(body).encode("utf-8"))
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/json")
    req.add_header("User-Agent", USER_AGENT)
    req.add_header("Authorization", auth_header())
    if body is not None:
        req.add_header("Content-Type", "application/json")
    for key, value in (headers or {}).items():
        req.add_header(key, value)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            text = resp.read().decode("utf-8")
            return json.loads(text) if text else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise JiraError(f"HTTP {exc.code} {method} {path}: {detail[:600]}") from exc
    except urllib.error.URLError as exc:
        raise JiraError(f"Request failed {method} {path}: {exc.reason}") from exc


# ---------------------------------------------------------------- markdown -> ADF

INLINE = re.compile(
    r"\*\*(?P<b>.+?)\*\*"
    r"|`(?P<c>[^`]+)`"
    r"|\[\[(?P<col>green|red|yellow):(?P<ct>.+?)\]\](?!\])"
    r"|\[(?P<lt>[^\]]+)\]\((?P<lu>[^)\s]+)\)"
)


def text_node(text: str, marks: list[dict]) -> dict:
    node: dict[str, Any] = {"type": "text", "text": text}
    if marks:
        node["marks"] = marks
    return node


def inline(text: str, marks: list[dict] | None = None) -> list[dict]:
    marks = marks or []
    nodes: list[dict] = []
    pos = 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            nodes.append(text_node(text[pos:m.start()], marks))
        if m.group("b") is not None:
            nodes += inline(m.group("b"), marks + [{"type": "strong"}])
        elif m.group("c") is not None:
            nodes.append(text_node(m.group("c"), [{"type": "code"}]))
        elif m.group("col"):
            color = {"type": "textColor", "attrs": {"color": COLORS[m.group("col")]}}
            nodes += inline(m.group("ct"), marks + [color, {"type": "strong"}])
        else:
            nodes.append(text_node(m.group("lt"), marks + [{"type": "link", "attrs": {"href": m.group("lu")}}]))
        pos = m.end()
    if pos < len(text):
        nodes.append(text_node(text[pos:], marks))
    return [n for n in nodes if n.get("text", "x")]


def inline_lines(text: str) -> list[dict]:
    """Inline text where <br> or a newline becomes a hard break."""
    out: list[dict] = []
    for i, part in enumerate(re.split(r"<br\s*/?>|\n", text)):
        if i:
            out.append({"type": "hardBreak"})
        out += inline(part.strip())
    return out


IMAGE = re.compile(r"!\[([^\]]*)\]\(attachment:([^)]+)\)")
# attachment file name -> Jira media id, filled before the ADF is built (see load_media)
MEDIA: dict[str, str] = {}


VIDEO_EXT = (".mp4", ".webm", ".mov", ".m4v")


def media_node(name: str) -> dict:
    media_id = MEDIA.get(name) or f"<media id of {name} - resolved when sent>"
    attrs: dict[str, Any] = {"type": "file", "id": media_id, "collection": ""}
    single: dict[str, Any] = {"layout": "center"}
    if name.lower().endswith(VIDEO_EXT):
        # videos fill the container width (100%) with a 16:9 frame; the wide layout breaks out of
        # lists and table cells and gets cropped by the page sidebar
        single.update({"width": 100, "widthType": "percentage"})
        attrs.update({"width": 1280, "height": 720})
    return {
        "type": "mediaSingle", "attrs": single,
        "content": [{"type": "media", "attrs": attrs}],
    }


def blocks(text: str) -> list[dict]:
    """Paragraph(s) for a text; each ![alt](attachment:file) becomes an embedded image/video block."""
    out: list[dict] = []
    pos = 0
    for m in IMAGE.finditer(text):
        before = text[pos:m.start()]
        if before.strip():
            out.append({"type": "paragraph", "content": inline_lines(before)})
        out.append(media_node(m.group(2)))
        pos = m.end()
    rest = text[pos:]
    if rest.strip() or not out:
        out.append({"type": "paragraph", "content": inline_lines(rest)})
    return out


def paragraph(text: str) -> dict:
    return {"type": "paragraph", "content": inline_lines(text)}


def split_row(line: str) -> list[str]:
    line = line.strip().replace("\\|", "\u0000")
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell.replace("\u0000", "|").strip() for cell in line.split("|")]


def is_block_start(line: str) -> bool:
    s = line.strip()
    return bool(
        s.startswith("```") or re.match(r"#{1,6}\s", s) or re.match(r"[-*]\s+", s)
        or re.match(r"\d+\.\s+", s) or s.startswith("|") or re.match(r"-{3,}$", s)
    )


def md_to_adf(md: str) -> dict:
    lines = md.replace("\r\n", "\n").split("\n")
    content: list[dict] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
        elif stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            code: list[str] = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            node: dict[str, Any] = {"type": "codeBlock", "content": [{"type": "text", "text": "\n".join(code) or " "}]}
            if lang:
                node["attrs"] = {"language": lang}
            content.append(node)
        elif re.match(r"#{1,6}\s", stripped):
            level = len(stripped) - len(stripped.lstrip("#"))
            content.append({"type": "heading", "attrs": {"level": level}, "content": inline(stripped[level:].strip())})
            i += 1
        elif re.match(r"-{3,}$", stripped):
            content.append({"type": "rule"})
            i += 1
        elif re.match(r"[-*]\s+", stripped) or re.match(r"\d+\.\s+", stripped):
            ordered = bool(re.match(r"\d+\.\s+", stripped))
            items = []
            marker = r"\s*\d+\.\s+" if ordered else r"\s*[-*]\s+"
            while i < len(lines) and re.match(marker, lines[i]):
                items.append({"type": "listItem", "content": blocks(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", lines[i]))})
                i += 1
            content.append({"type": "orderedList" if ordered else "bulletList", "content": items})
        elif stripped.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_row(lines[i])
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            width = max(len(r) for r in rows)
            table_rows = []
            # A verification table starts with STT. Jira drops a zero width and ignores the table unless every
            # column has a positive width, so set all four columns. STT stays narrow.
            stt_widths = {
                "STT": 48,
                "Scenario": 340,
                "Evidence": 180,
                "Status": 80,
                "Screen": 100,
                "Steps/Actual": 280,
                "Expected": 280,
            }
            stt = bool(rows) and rows[0] and rows[0][0].strip() == "STT" and len(rows[0]) == 4
            for index, cells in enumerate(rows):
                cell_type = "tableHeader" if index == 0 else "tableCell"
                cells = cells + [""] * (width - len(cells))
                row_cells = []
                for col, text in enumerate(cells):
                    cell: dict[str, Any] = {"type": cell_type, "content": blocks(text)}
                    if stt:
                        header = rows[0][col].strip() if col < len(rows[0]) else ""
                        cell["attrs"] = {"colwidth": [stt_widths.get(header, 160)]}
                    row_cells.append(cell)
                table_rows.append({"type": "tableRow", "content": row_cells})
            content.append({"type": "table", "attrs": {"isNumberColumnEnabled": False, "layout": "default"}, "content": table_rows})
        else:
            block = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip() and not is_block_start(lines[i]):
                block.append(lines[i].strip())
                i += 1
            content.extend(blocks("\n".join(block)))
    return {"version": 1, "type": "doc", "content": content or [{"type": "paragraph", "content": []}]}


def adf_to_text(node: Any) -> str:
    if isinstance(node, list):
        return "".join(adf_to_text(n) for n in node)
    if not isinstance(node, dict):
        return ""
    kind = node.get("type")
    if kind == "text":
        return node.get("text", "")
    if kind == "hardBreak":
        return "\n"
    if kind == "mediaSingle":
        return "[embedded file]\n"
    inner = adf_to_text(node.get("content", []))
    if kind in ("paragraph", "heading", "listItem", "codeBlock"):
        return inner + "\n"
    if kind == "tableCell" or kind == "tableHeader":
        return inner.strip() + " | "
    if kind == "tableRow":
        return inner.rstrip(" | ") + "\n"
    return inner


# ---------------------------------------------------------------- attachments

def read_text_arg(args: argparse.Namespace) -> str:
    if getattr(args, "body_file", None):
        return Path(args.body_file).read_text(encoding="utf-8")
    if getattr(args, "body", None) is not None:
        return args.body
    raise JiraError("Provide --body-file or --body")


def check_files(paths: list[str]) -> list[Path]:
    files = [Path(p) for p in paths or []]
    for f in files:
        if not f.is_file():
            raise JiraError(f"Attachment not found: {f}")
    return files


def upload_attachments(key: str, files: list[Path]) -> list[dict]:
    uploaded: list[dict] = []
    for path in files:
        boundary = uuid.uuid4().hex
        ctype = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        head = (
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{path.name}\"\r\n"
            f"Content-Type: {ctype}\r\n\r\n"
        ).encode("utf-8")
        payload = head + path.read_bytes() + f"\r\n--{boundary}--\r\n".encode("utf-8")
        result = request(
            "POST", f"/rest/api/3/issue/{key}/attachments", raw=payload,
            headers={"X-Atlassian-Token": "no-check", "Content-Type": f"multipart/form-data; boundary={boundary}"},
        )
        for item in result:
            uploaded.append({"id": item["id"], "filename": item["filename"], "size": item.get("size"),
                             "url": f"{base_url()}/rest/api/3/attachment/content/{item['id']}"})
    return uploaded


def resolve_attachment_links(markdown: str, uploaded: list[dict]) -> str:
    """Replace [text](attachment:file.png) with the uploaded attachment URL."""
    by_name = {u["filename"]: u["url"] for u in uploaded}

    def swap(m: re.Match) -> str:
        name = m.group(2)
        if name not in by_name:
            raise JiraError(f"Markdown links attachment:{name} but no such file was attached (use --attach)")
        return f"[{m.group(1)}]({by_name[name]})"

    return re.sub(r"(?<!!)\[([^\]]+)\]\(attachment:([^)]+)\)", swap, markdown)


def has_attachment_links(markdown: str) -> bool:
    return bool(re.search(r"\]\(attachment:", markdown))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):  # keep the 3xx so we can read Location
        return None


def media_id_of(attachment_id: str) -> str:
    """Jira embeds files in ADF by media id, which the attachment content URL redirects to."""
    req = urllib.request.Request(f"{base_url()}/rest/api/3/attachment/content/{attachment_id}", method="GET")
    req.add_header("Authorization", auth_header())
    req.add_header("User-Agent", USER_AGENT)
    try:
        urllib.request.build_opener(_NoRedirect).open(req, timeout=60)
    except urllib.error.HTTPError as exc:
        location = exc.headers.get("Location", "")
        found = re.search(r"/file/([0-9a-fA-F-]{36})", location)
        if found:
            return found.group(1)
    raise JiraError(f"Could not resolve the media id of attachment {attachment_id}; embed it as a link instead")


def load_media(markdown: str, attachments: list[dict], *, dry_run: bool) -> None:
    """Fill MEDIA for every ![alt](attachment:file) in the markdown from the given attachments."""
    by_name = {a["filename"]: a["id"] for a in attachments}
    for name in dict.fromkeys(m.group(2) for m in IMAGE.finditer(markdown)):
        if name in by_name and not dry_run:
            MEDIA[name] = media_id_of(by_name[name])
        elif not dry_run:
            raise JiraError(f"![..](attachment:{name}) but no attachment named {name} (use --attach or check the issue)")


def issue_attachments(key: str) -> list[dict]:
    return request("GET", f"/rest/api/3/issue/{key}?fields=attachment")["fields"].get("attachment", [])


def build_adf(markdown: str, attachments: list[dict], *, dry_run: bool = False) -> dict:
    """Markdown -> ADF. attachment:<file> links become URLs; ![alt](attachment:<file>) embeds the image/video.

    In a dry run nothing is resolved: embedded files show a placeholder id.
    """
    if has_attachment_links(markdown) and not dry_run:
        load_media(markdown, attachments, dry_run=False)
        urls = [{"filename": a["filename"], "url": f"{base_url()}/rest/api/3/attachment/content/{a['id']}"} for a in attachments]
        markdown = resolve_attachment_links(markdown, urls)
    return md_to_adf(markdown)


# ---------------------------------------------------------------- commands

def out(data: Any) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_whoami(args) -> None:
    me = request("GET", "/rest/api/3/myself")
    out({k: me.get(k) for k in ("displayName", "accountId", "emailAddress", "timeZone", "active")} | {"site": base_url()})


def cmd_project(args) -> None:
    project = request("GET", f"/rest/api/3/project/{args.project}")
    statuses = request("GET", f"/rest/api/3/project/{args.project}/statuses")
    out({
        "key": project["key"], "name": project["name"],
        "issue_types": [t["name"] for t in project.get("issueTypes", [])],
        "statuses_by_type": {s["name"]: [x["name"] for x in s["statuses"]] for s in statuses},
        "priorities": [p["name"] for p in request("GET", "/rest/api/3/priority")],
        "priority_map_used_for_bugs": PRIORITY_MAP,
    })


def cmd_get(args) -> None:
    issue = request("GET", f"/rest/api/3/issue/{args.key}?fields=summary,issuetype,status,assignee,reporter,priority,labels,description,attachment,comment")
    f = issue["fields"]
    out({
        "key": issue["key"], "url": f"{base_url()}/browse/{issue['key']}", "summary": f["summary"],
        "type": f["issuetype"]["name"], "status": f["status"]["name"],
        "assignee": (f.get("assignee") or {}).get("displayName"), "reporter": (f.get("reporter") or {}).get("displayName"),
        "priority": (f.get("priority") or {}).get("name"), "labels": f.get("labels"),
        "description": adf_to_text(f.get("description")).strip(),
        "attachments": [{"id": a["id"], "filename": a["filename"]} for a in f.get("attachment", [])],
        "comments": [{"author": c["author"]["displayName"], "created": c["created"], "body": adf_to_text(c["body"]).strip()}
                     for c in f.get("comment", {}).get("comments", [])],
    })


def cmd_search(args) -> None:
    result = request("POST", "/rest/api/3/search/jql", {"jql": args.jql, "maxResults": args.max, "fields": ["summary", "status", "issuetype", "assignee"]})
    out([{"key": i["key"], "summary": i["fields"]["summary"], "type": i["fields"]["issuetype"]["name"],
          "status": i["fields"]["status"]["name"], "assignee": (i["fields"].get("assignee") or {}).get("displayName"),
          "url": f"{base_url()}/browse/{i['key']}"} for i in result.get("issues", [])])


def cmd_transitions(args) -> None:
    out([{"name": t["name"], "to": t["to"]["name"]} for t in request("GET", f"/rest/api/3/issue/{args.key}/transitions")["transitions"]])


def find_transition(key: str, target: str) -> dict:
    options = request("GET", f"/rest/api/3/issue/{key}/transitions")["transitions"]
    wanted = " ".join(target.split()).casefold()
    hits = [t for t in options if " ".join(t["to"]["name"].split()).casefold() == wanted or " ".join(t["name"].split()).casefold() == wanted]
    if len(hits) != 1:
        names = ", ".join(sorted({t["to"]["name"] for t in options}))
        raise JiraError(f"Status '{target}' is not an unambiguous transition for {key}. Available: {names}. Ask the user which one to use; do not guess.")
    return hits[0]


def finish_write(args, preview: dict) -> bool:
    if args.yes:
        return True
    out({"dry_run": True, "note": "Nothing was sent. Re-run with --yes after the user authorizes this action.", **preview})
    return False


def cmd_create(args) -> None:
    project = request("GET", f"/rest/api/3/project/{args.project}")
    types = [t["name"] for t in project.get("issueTypes", [])]
    if args.type not in types:
        raise JiraError(f"Issue type '{args.type}' does not exist in {args.project}. Available: {', '.join(types)}. Ask the user; do not substitute silently.")
    if args.priority not in PRIORITY_MAP:
        raise JiraError(f"--priority must be one of {', '.join(PRIORITY_MAP)} (mapped to Jira: {PRIORITY_MAP})")
    if args.parent and args.type != "Subtask":
        raise JiraError("--parent is only valid with --type Subtask")
    if args.type == "Subtask" and not args.parent:
        raise JiraError("--type Subtask needs --parent <KEY> (the parent task)")
    body = read_text_arg(args)
    files = check_files(args.attach)
    fields: dict[str, Any] = {
        "project": {"key": args.project}, "issuetype": {"name": args.type}, "summary": args.title,
        "description": md_to_adf(body), "priority": {"name": PRIORITY_MAP[args.priority]},
    }
    if args.parent:
        fields["parent"] = {"key": args.parent}
    # Layer and Platform have no dedicated Jira field in KAN: they go in Details as labels.
    # Layer is optional: it is only labelled when the QC could determine it.
    labels = [args.layer, args.platform] + [x.strip() for x in (args.labels or "").split(",") if x.strip()]
    fields["labels"] = list(dict.fromkeys(x for x in labels if x))
    if not finish_write(args, {"action": "create issue", "payload": fields, "attach": [str(f) for f in files]}):
        return
    # first create without embedded media (it needs the uploaded files), then fill the description in
    fields["description"] = md_to_adf(IMAGE.sub(lambda m: m.group(1) or m.group(2), body))
    created = request("POST", "/rest/api/3/issue", {"fields": fields})
    key = created["key"]
    uploaded = upload_attachments(key, files) if files else []
    if uploaded and has_attachment_links(body):
        request("PUT", f"/rest/api/3/issue/{key}", {"fields": {"description": build_adf(body, issue_attachments(key))}})
    out({"key": key, "url": f"{base_url()}/browse/{key}", "attachments": uploaded})


def cmd_edit(args) -> None:
    fields: dict[str, Any] = {}
    update: dict[str, Any] = {}
    if args.title:
        fields["summary"] = args.title
    if args.priority:
        if args.priority not in PRIORITY_MAP:
            raise JiraError(f"--priority must be one of {', '.join(PRIORITY_MAP)}")
        fields["priority"] = {"name": PRIORITY_MAP[args.priority]}
    if args.body_file or args.body is not None:
        body = read_text_arg(args)
        # attachment:<name> refers to files already on the issue
        fields["description"] = build_adf(body, issue_attachments(args.key), dry_run=not args.yes)
    if args.add_labels:
        update["labels"] = [{"add": x.strip()} for x in args.add_labels.split(",") if x.strip()]
    if not fields and not update:
        raise JiraError("Nothing to change: pass --title, --priority, --body-file/--body or --add-labels")
    if not finish_write(args, {"action": f"edit {args.key}", "fields": fields, "update": update}):
        return
    request("PUT", f"/rest/api/3/issue/{args.key}", {"fields": fields, "update": update} if update else {"fields": fields})
    out({"key": args.key, "url": f"{base_url()}/browse/{args.key}", "changed": sorted(list(fields) + list(update))})


def cmd_comment(args) -> None:
    body = read_text_arg(args)
    files = check_files(args.attach)
    adf = md_to_adf(body)
    if not finish_write(args, {"action": f"comment on {args.key}", "body": adf, "attach": [str(f) for f in files]}):
        return
    uploaded = upload_attachments(args.key, files) if files else []
    if has_attachment_links(body):
        adf = build_adf(body, issue_attachments(args.key))
    comment = request("POST", f"/rest/api/3/issue/{args.key}/comment", {"body": adf})
    out({"comment_id": comment["id"], "url": f"{base_url()}/browse/{args.key}?focusedCommentId={comment['id']}", "attachments": uploaded})


def cmd_edit_comment(args) -> None:
    body = read_text_arg(args)
    adf = build_adf(body, issue_attachments(args.key), dry_run=not args.yes)
    if not finish_write(args, {"action": f"edit comment {args.comment_id} on {args.key}", "body": adf}):
        return
    request("PUT", f"/rest/api/3/issue/{args.key}/comment/{args.comment_id}", {"body": adf})
    out({"comment_id": args.comment_id, "url": f"{base_url()}/browse/{args.key}?focusedCommentId={args.comment_id}"})


def cmd_attach(args) -> None:
    files = check_files(args.files)
    if not finish_write(args, {"action": f"attach to {args.key}", "files": [str(f) for f in files]}):
        return
    out({"attachments": upload_attachments(args.key, files)})


def cmd_transition(args) -> None:
    transition = find_transition(args.key, args.to)
    if not finish_write(args, {"action": f"transition {args.key}", "to": transition["to"]["name"], "transition": transition["name"]}):
        return
    request("POST", f"/rest/api/3/issue/{args.key}/transitions", {"transition": {"id": transition["id"]}})
    out({"key": args.key, "status": request("GET", f"/rest/api/3/issue/{args.key}?fields=status")["fields"]["status"]["name"]})


def link_types() -> list[dict]:
    return request("GET", "/rest/api/3/issueLinkType")["issueLinkTypes"]


def cmd_link_types(args) -> None:
    out([{"name": t["name"], "outward": t["outward"], "inward": t["inward"]} for t in link_types()])


def cmd_link(args) -> None:
    """Link two issues. The first key is the inward issue, the second the outward issue (the text of the type's outward side reads 'first <outward> second')."""
    types = link_types()
    hits = [t for t in types if t["name"].casefold() == args.type.casefold()]
    if len(hits) != 1:
        raise JiraError(f"Link type '{args.type}' does not exist. Available: {', '.join(t['name'] for t in types)}. Ask the user; do not guess.")
    link_type = hits[0]
    if args.from_key == args.to_key:
        raise JiraError("Cannot link an issue to itself")
    existing = request("GET", f"/rest/api/3/issue/{args.from_key}?fields=issuelinks")["fields"].get("issuelinks", [])
    for item in existing:
        other = (item.get("outwardIssue") or item.get("inwardIssue") or {}).get("key")
        if other == args.to_key and item["type"]["name"] == link_type["name"]:
            raise JiraError(f"{args.from_key} and {args.to_key} are already linked with '{link_type['name']}'")
    payload = {
        "type": {"name": link_type["name"]},
        "outwardIssue": {"key": args.from_key},
        "inwardIssue": {"key": args.to_key},
    }
    reads = f"{args.from_key} {link_type['outward']} {args.to_key}"
    if not finish_write(args, {"action": "link issues", "link": reads, "payload": payload}):
        return
    request("POST", "/rest/api/3/issueLink", payload)
    out({"linked": reads})


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Jira client for QA-AI (dry run for writes unless --yes)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("whoami").set_defaults(func=cmd_whoami)
    p = sub.add_parser("project", help="issue types, statuses, priorities of a project"); p.add_argument("project"); p.set_defaults(func=cmd_project)
    p = sub.add_parser("get", help="read an issue"); p.add_argument("key"); p.set_defaults(func=cmd_get)
    p = sub.add_parser("search"); p.add_argument("jql"); p.add_argument("--max", type=int, default=20); p.set_defaults(func=cmd_search)
    p = sub.add_parser("transitions"); p.add_argument("key"); p.set_defaults(func=cmd_transitions)

    def writes(p: argparse.ArgumentParser) -> None:
        p.add_argument("--yes", action="store_true", help="actually send; without it only a dry run is printed")

    p = sub.add_parser("create", help="create an issue from a markdown body"); writes(p)
    p.add_argument("--project", required=True); p.add_argument("--type", default="Bug")
    p.add_argument("--parent", help="parent issue key; required for (and only valid with) --type Subtask")
    p.add_argument("--title", required=True); p.add_argument("--priority", required=True, help="Critical|High|Medium|Low")
    p.add_argument("--layer", choices=["FE", "BE"], help="stored as a label in Details; omit when the layer cannot be determined")
    p.add_argument("--platform", required=True, choices=["WEB", "MB"], help="stored as a label in Details")
    p.add_argument("--body-file"); p.add_argument("--body"); p.add_argument("--labels", help="extra labels, comma separated, existing labels only")
    p.add_argument("--attach", nargs="*", default=[]); p.set_defaults(func=cmd_create)

    p = sub.add_parser("edit", help="change title, priority, description or add labels of an existing issue"); writes(p)
    p.add_argument("key"); p.add_argument("--title"); p.add_argument("--priority", help="Critical|High|Medium|Low")
    p.add_argument("--body-file"); p.add_argument("--body"); p.add_argument("--add-labels"); p.set_defaults(func=cmd_edit)

    p = sub.add_parser("edit-comment", help="replace the body of an existing comment"); writes(p)
    p.add_argument("key"); p.add_argument("comment_id"); p.add_argument("--body-file"); p.add_argument("--body"); p.set_defaults(func=cmd_edit_comment)

    p = sub.add_parser("comment", help="add a markdown comment"); writes(p)
    p.add_argument("key"); p.add_argument("--body-file"); p.add_argument("--body"); p.add_argument("--attach", nargs="*", default=[]); p.set_defaults(func=cmd_comment)

    p = sub.add_parser("attach"); writes(p); p.add_argument("key"); p.add_argument("files", nargs="+"); p.set_defaults(func=cmd_attach)
    p = sub.add_parser("transition", help="move an issue to a status by name"); writes(p)
    p.add_argument("key"); p.add_argument("--to", required=True); p.set_defaults(func=cmd_transition)

    sub.add_parser("link-types", help="list the issue link types of the site").set_defaults(func=cmd_link_types)
    p = sub.add_parser("link", help="link two issues; reads '<from_key> <outward text of the type> <to_key>'"); writes(p)
    p.add_argument("from_key"); p.add_argument("to_key"); p.add_argument("--type", required=True, help="link type name, see link-types")
    p.set_defaults(func=cmd_link)
    return parser


def main() -> int:
    load_env()
    args = build_parser().parse_args()
    try:
        args.func(args)
        return 0
    except JiraError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
