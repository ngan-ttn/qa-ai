"""Read QA-AI test-case workbooks (XLSX) and summarize execution status and bugs.

Stdlib only. The counts are computed from the `Test Cases` sheet cells (not from the
`Report Test Case` sheet) because workbook formulas have no cached values until Excel opens them.
The rules mirror the export workbook: scripts/export/export_artifact.py.
"""
from __future__ import annotations

import re
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

TC_STATUSES = ["PASS", "FAIL", "NOT RUN", "PENDING"]
BUG_PRIORITIES = ["Critical", "High", "Medium", "Low"]
BUG_STATUSES = ["Open", "In Progress", "Ready to Test", "Done"]
TC_STATUS_COLORS = {"PASS": "#70AD47", "FAIL": "#FF5050", "NOT RUN": "#BFBFBF", "PENDING": "#FFD966"}
BUG_PRIORITY_COLORS = {"Critical": "#C00000", "High": "#FF5050", "Medium": "#FFD966", "Low": "#70AD47"}
BUG_STATUS_COLORS = {"Open": "#FF5050", "In Progress": "#FFD966", "Ready to Test": "#5B9BD5", "Done": "#70AD47"}
OTHER = "Khác"
BLANK = "Chưa ghi"
SAMPLE_PROJECT = "Mẫu"
TEST_CASE_SHEET = "Test Cases"
BUG_SHEET = "Bug Tracking"
SAMPLE_HINTS = ("sample", "demo", "example", "template")

_cache: dict[tuple[str, float], dict] = {}


def _col_index(ref: str) -> int:
    letters = re.match(r"[A-Z]+", ref).group(0)
    value = 0
    for char in letters:
        value = value * 26 + (ord(char) - 64)
    return value - 1


def _text(node) -> str:
    return "".join(t.text or "" for t in node.iter(f"{{{NS['m']}}}t"))


def read_sheet(path: Path, sheet_name: str) -> list[list[str]] | None:
    """Return the sheet as rows of strings, or None when the sheet does not exist."""
    with zipfile.ZipFile(path) as archive:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels.findall("rel:Relationship", NS)}
        target = None
        for sheet in workbook.find("m:sheets", NS):
            if sheet.get("name") == sheet_name:
                target = targets.get(sheet.get(f"{{{NS['r']}}}id"))
        if target is None:
            return None
        sheet_path = target.lstrip("/") if target.startswith("/") else f"xl/{target}"
        shared: list[str] = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = [_text(si) for si in root.findall("m:si", NS)]
        root = ET.fromstring(archive.read(sheet_path))
    rows: list[list[str]] = []
    for row in root.iter(f"{{{NS['m']}}}row"):
        cells: dict[int, str] = {}
        for cell in row.findall("m:c", NS):
            kind = cell.get("t")
            if kind == "inlineStr":
                value = _text(cell.find("m:is", NS)) if cell.find("m:is", NS) is not None else ""
            else:
                v = cell.find("m:v", NS)
                value = v.text if v is not None and v.text is not None else ""
                if kind == "s" and value != "":
                    value = shared[int(value)]
            cells[_col_index(cell.get("r"))] = value.strip()
        if cells:
            width = max(cells) + 1
            rows.append([cells.get(i, "") for i in range(width)])
    return rows


def _canonical(value: str, allowed: list[str]) -> str:
    if not value:
        return BLANK
    for item in allowed:
        if value.strip().lower() == item.lower():
            return item
    return OTHER


def _distribution(values, allowed: list[str], colors: dict[str, str], total: int) -> list[dict]:
    """`values` is a list of names or a Counter of name -> count."""
    counts = values if isinstance(values, Counter) else Counter(values)
    items = [{"name": name, "count": counts.get(name, 0), "color": colors.get(name)} for name in allowed]
    for name in (BLANK, OTHER):
        if counts.get(name):
            items.append({"name": name, "count": counts[name], "color": "#D9D1C3"})
    for item in items:
        item["percent"] = round(item["count"] * 100 / total, 1) if total else 0
    return items


def _bug_ids(text: str) -> list[str]:
    """Distinct bug IDs in a BUG ID cell. One cell may hold several IDs separated by ; , or spaces."""
    found: list[str] = []
    for token in re.split(r"[;,\s]+", text or ""):
        token = token.strip()
        if token and token.upper() not in (b.upper() for b in found):
            found.append(token)
    return found


def _aligned(cell: str, count: int) -> list[str]:
    """Values of a Bug Priority / Bug Status cell for `count` BUG IDs: `a; b` is matched by position, one value applies to all."""
    parts = [part.strip() for part in (cell or "").split(";")]
    parts = ["" if part == "-" else part for part in parts]
    if len(parts) == count:
        return parts
    if len(parts) == 1:
        return parts * count
    return [""] * count


def _merge_bug(bugs: dict, bug_id: str, priority: str, status: str) -> None:
    """Record one real bug once, however many test cases or files mention it.

    The first value wins; a blank (BLANK) field is filled by a later row that has it.
    """
    key = bug_id.upper()
    old = bugs.get(key)
    if old is None:
        bugs[key] = (priority, status)
        return
    bugs[key] = (old[0] if old[0] != BLANK else priority, old[1] if old[1] != BLANK else status)


def _bug_counts(bugs: dict) -> dict:
    """bugs: BUG ID -> (priority, status). Every bug counts once."""
    total = len(bugs)
    return {
        "total": total,
        "priority": _distribution([p for p, _ in bugs.values()], BUG_PRIORITIES, BUG_PRIORITY_COLORS, total),
        "status": _distribution([s for _, s in bugs.values()], BUG_STATUSES, BUG_STATUS_COLORS, total),
    }


def _new_bucket() -> dict:
    return {"total": 0, "status": Counter(), "bugs": {}}


def _add_bucket(target: dict, source: dict) -> None:
    target["total"] += source["total"]
    target["status"].update(source["status"])
    for bug_id, (priority, status) in source["bugs"].items():
        _merge_bug(target["bugs"], bug_id, priority, status)


def _bucket_view(bucket: dict, name: str) -> dict:
    total = bucket["total"]
    return {
        "name": name,
        "total": total,
        "status": _distribution(bucket["status"], TC_STATUSES, TC_STATUS_COLORS, total),
        "bugs": _bug_counts(bucket["bugs"]),
    }


def summarize(path: Path) -> dict:
    stamp = (str(path), path.stat().st_mtime)
    if stamp in _cache:
        return _cache[stamp]
    result = _summarize(path)
    _cache[stamp] = result
    return result


def _summarize(path: Path) -> dict:
    rows = read_sheet(path, TEST_CASE_SHEET)
    base = {
        "total": 0, "has_execution": False, "status": [], "bugs": None, "bug_rows": [], "fail_without_bug": [],
        "error": None, "_records": [],
    }
    if not rows:
        return {**base, "error": f"Không tìm thấy sheet '{TEST_CASE_SHEET}' trong file này."}
    header = rows[0]
    index = {name: i for i, name in enumerate(header)}
    if "Test Case ID" not in index:
        return {**base, "error": "Sheet không có cột 'Test Case ID'."}

    def get(row: list[str], name: str) -> str:
        i = index.get(name)
        return row[i] if i is not None and i < len(row) else ""

    records = [row for row in rows[1:] if get(row, "Test Case ID")]
    total = len(records)
    has_execution = "Status" in index
    summary = {**base, "total": total, "has_execution": has_execution}

    statuses = [_canonical(get(r, "Status"), TC_STATUSES) if has_execution else BLANK for r in records]
    summary["_records"] = [{"id": get(record, "Test Case ID"), "status": status} for record, status in zip(records, statuses)]
    if not has_execution:
        return summary

    summary["status"] = _distribution(statuses, TC_STATUSES, TC_STATUS_COLORS, total)
    bug_records = [r for r in records if get(r, "BUG ID")]

    # One entry per ticket. A workbook with a `Bug Tracking` sheet is the source of truth for priority and status of
    # each ticket, so a test case with several bugs counts every bug under its own priority and status. Older
    # workbooks have no such sheet: then the per-row cells are used, matched to the BUG IDs by position.
    tracking: dict[str, tuple[str, str]] = {}
    bug_sheet = read_sheet(path, BUG_SHEET)
    sheet_ids: list[str] = []
    if bug_sheet:
        bug_index = {name: i for i, name in enumerate(bug_sheet[0])}

        def bug_get(row: list[str], name: str) -> str:
            i = bug_index.get(name)
            return row[i] if i is not None and i < len(row) else ""

        for row in bug_sheet[1:]:
            bug_id = bug_get(row, "Bug ID")
            if bug_id:
                sheet_ids.append(bug_id)
                _merge_bug(
                    tracking, bug_id,
                    _canonical(bug_get(row, "Bug Priority"), BUG_PRIORITIES), _canonical(bug_get(row, "Bug Status"), BUG_STATUSES),
                )

    unique_bugs: dict = {}
    for bug_id in sheet_ids:
        _merge_bug(unique_bugs, bug_id, *tracking[bug_id.upper()])
    bug_rows = []
    for record in bug_records:
        ids = _bug_ids(get(record, "BUG ID"))
        priorities = _aligned(get(record, "Bug Priority"), len(ids))
        bug_statuses = _aligned(get(record, "Bug Status"), len(ids))
        for position, bug_id in enumerate(ids):
            if bug_sheet:
                priority, bug_status = tracking.get(bug_id.upper(), (BLANK, BLANK))
            else:
                priority = _canonical(priorities[position], BUG_PRIORITIES)
                bug_status = _canonical(bug_statuses[position], BUG_STATUSES)
            _merge_bug(unique_bugs, bug_id, priority, bug_status)
            bug_rows.append({
                "test_case_id": get(record, "Test Case ID"),
                "title": get(record, "Test Case Title"),
                "status": _canonical(get(record, "Status"), TC_STATUSES),
                "bug_id": bug_id,
                "bug_priority": priority,
                "bug_status": bug_status,
                "note": get(record, "Note"),
            })
    # `bugs.total` is the number of distinct bug IDs, not the number of test cases that mention a bug.
    summary["_bugs"] = unique_bugs
    summary["bugs"] = _bug_counts(unique_bugs)
    summary["bug_rows"] = bug_rows
    summary["fail_without_bug"] = [
        {"test_case_id": get(r, "Test Case ID"), "title": get(r, "Test Case Title"), "note": get(r, "Note")}
        for r, status in zip(records, statuses)
        if status == "FAIL" and not get(r, "BUG ID")
    ]
    return summary


def public(summary: dict) -> dict:
    """Drop internal counters before sending a per-workbook summary to the browser."""
    return {k: v for k, v in summary.items() if not k.startswith("_")}


def _is_testcase_workbook(path: Path) -> bool:
    """True when the workbook has a Test Cases sheet. Unreadable files stay in the scan so overview can report them."""
    try:
        return bool(read_sheet(path, TEST_CASE_SHEET))
    except Exception:
        return True


def discover(repo_root: Path) -> list[dict]:
    """Find test-case workbooks: the shared example first, then workspace exports."""
    found: list[Path] = []
    example = repo_root / "shared" / "templates" / "export" / "Test-Cases.example.xlsx"
    if example.is_file():
        found.append(example)
    workspace = repo_root / "workspace" / "projects"
    if workspace.is_dir():
        # Two layouts: <project>/features/<feature>/exports/**/ and the flat <project>/TestCase/<ticket>/ (Demo).
        candidates = list(workspace.glob("*/features/*/exports/**/*.xlsx"))
        candidates += workspace.glob("*/TestCase/*/*.xlsx")
        extra = sorted(
            (p for p in candidates if not p.name.startswith("~$") and _is_testcase_workbook(p)),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        found.extend(extra)
    items = []
    for path in found:
        rel = path.relative_to(repo_root).as_posix()
        sample = rel.startswith("shared/templates/") or any(h in path.name.lower() for h in SAMPLE_HINTS)
        parts = path.relative_to(repo_root).parts
        project = feature = None
        if rel.startswith("workspace/projects/") and len(parts) >= 5:
            project, feature = parts[2], parts[4]
            label = f"{project} / {feature} / {path.name}"
        else:
            label = path.name
        source = None
        if project:
            source_dir = repo_root / "workspace" / "projects" / project / "features" / feature / "source"
            # The requirement (FRS/REQ) this feature was built from: prefer source/requirements/, else any source file.
            for folder in (source_dir / "requirements", source_dir):
                if folder.is_dir():
                    files = sorted(p.name for p in folder.rglob("*") if p.is_file())
                    if files:
                        source = files[0]
                        break
            if source is None and parts[3] == "TestCase":
                # Flat layout: the ticket snapshot lives in <project>/Requirement/<ticket>/<ticket>.md
                ticket_md = repo_root / "workspace" / "projects" / project / "Requirement" / feature / f"{feature}.md"
                if ticket_md.is_file():
                    source = ticket_md.name
        items.append({
            "id": rel, "label": label + (" (mẫu)" if sample else ""), "sample": sample, "path": path,
            "project": project, "feature": feature, "source": source,
        })
    return items


def _add_record(bucket: dict, record: dict) -> None:
    bucket["total"] += 1
    bucket["status"][record["status"]] += 1


def overview(items: list[dict], include_samples: bool) -> dict:
    """Aggregate workbooks per project and per module.

    A project has many requirements (features) and a requirement may have several test-case files, so a
    module (feature / FRS) aggregates every non-sample workbook in that feature. The same Test Case ID
    appearing in more than one file of a feature is counted once (the most recently modified file wins), so
    re-exports of the same file are not double counted; such repeats are reported as `duplicates`.
    When requested, one representative sample file (the shared example) appears under project "Mẫu".
    """
    def newest_first(group: list[dict]) -> list[dict]:
        return sorted(group, key=lambda i: i["path"].stat().st_mtime, reverse=True)

    grouped: dict[tuple, list[dict]] = {}
    for item in items:
        if not item["sample"]:
            grouped.setdefault((item["project"] or "(không rõ dự án)", item["feature"] or item["path"].stem), []).append(item)
    units = [(project, feature, newest_first(group)) for (project, feature), group in grouped.items()]
    if include_samples:
        samples = [item for item in items if item["sample"]]
        # variants of the same sample must not be added together: keep one representative
        shared = [item for item in samples if item["id"].startswith("shared/templates/")]
        representative = shared[:1] or newest_first(samples)[:1]
        units += [(SAMPLE_PROJECT, item["path"].stem, [item]) for item in representative]

    projects: dict[str, dict] = {}
    skipped = []
    for project, module_name, files in units:
        entry = projects.setdefault(
            project, {"overall": _new_bucket(), "modules": {}, "sources": [], "has_execution": False}
        )
        module = {
            "bucket": _new_bucket(), "source": files[0].get("source"), "files": [], "duplicates": 0,
            "has_execution": False, "ids": set(),
        }
        for item in files:  # newest first: on a repeated Test Case ID the newest file wins
            try:
                summary = summarize(item["path"])
            except Exception as exc:  # unreadable or locked workbook
                skipped.append({"file": item["label"], "error": str(exc)})
                continue
            if summary.get("error"):
                skipped.append({"file": item["label"], "error": summary["error"]})
                continue
            counted = 0
            for record in summary["_records"]:
                if record["id"] in module["ids"]:
                    module["duplicates"] += 1
                    continue
                module["ids"].add(record["id"])
                counted += 1
                _add_record(module["bucket"], record)
                _add_record(entry["overall"], record)
            for bug_id, (priority, bug_status) in (summary.get("_bugs") or {}).items():  # each ticket once per module/project
                _merge_bug(module["bucket"]["bugs"], bug_id, priority, bug_status)
                _merge_bug(entry["overall"]["bugs"], bug_id, priority, bug_status)
            module["files"].append({"id": item["id"], "name": item["path"].name, "total": summary["total"], "counted": counted})
            module["has_execution"] = module["has_execution"] or summary["has_execution"]
            entry["sources"].append({"label": item["label"], "total": summary["total"], "has_execution": summary["has_execution"]})
            entry["has_execution"] = entry["has_execution"] or summary["has_execution"]
        if module["files"]:
            entry["modules"][module_name] = module
        elif not entry["modules"] and not entry["sources"]:
            del projects[project]

    result_projects = []
    grand = _new_bucket()
    for name in sorted(projects, key=lambda n: (n == SAMPLE_PROJECT, n.lower())):
        entry = projects[name]
        view = _bucket_view(entry["overall"], name)
        modules = []
        for module_name, module in sorted(entry["modules"].items(), key=lambda kv: (-kv[1]["bucket"]["total"], kv[0].lower())):
            module_view = _bucket_view(module["bucket"], module_name)
            module_view["source"] = module["source"]
            module_view["files"] = module["files"]
            module_view["file"] = ", ".join(f["name"] for f in module["files"])
            module_view["duplicates"] = module["duplicates"]
            module_view["has_execution"] = module["has_execution"]
            modules.append(module_view)
        view["modules"] = modules
        view["sources"] = entry["sources"]
        view["has_execution"] = entry["has_execution"]
        result_projects.append(view)
        _add_bucket(grand, entry["overall"])
    return {
        "include_samples": include_samples,
        "projects": result_projects,
        "overall": _bucket_view(grand, "Tất cả"),
        "skipped": skipped,
    }
