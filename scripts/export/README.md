# Export Scripts

The export group contains both the existing generic structured-data exporters and the Phase 17 canonical-artifact export layer.

## Canonical Artifact Export

```text
Canonical Markdown
→ strict parser
→ normalized export model
→ generic XLSX/CSV
→ export metadata
→ integrity validation
```

| Script | Responsibility |
|---|---|
| `parse_scenarios.py` | Parse the single canonical Test Scenario table into normalized records. |
| `parse_testcases.py` | Parse the single canonical Test Case table into normalized records. |
| `parse_coverage.py` | Parse the canonical Coverage Review finding inventory and preserve canonical statuses. |
| `parse_regression.py` | Parse regression impact records and the three canonical scope tiers. |
| `export_artifact.py` | Render supported canonical artifacts to generic XLSX/CSV and write provenance sidecars. |
| `validate_export.py` | Compare canonical source semantics with XLSX/CSV round-trip data and sidecar metadata. |

## Document Export (Word / PDF)

`export_document.py` exports requirement and other prose Markdown documents to Word (`.docx`) or PDF. The user chooses one format per run.

```bash
python scripts/export/export_document.py workspace/projects/Demo/Requirement/REQUIREMENTS.md --format docx
python scripts/export/export_document.py workspace/projects/Demo/Requirement/REQUIREMENTS.md --format pdf --output exports/REQUIREMENTS.pdf
python scripts/export/export_document.py workspace/projects/Demo/Requirement/REQUIREMENTS.md   # asks: 1 = Word, 2 = PDF
```

- Without `--format`, an interactive terminal prompts for the format; a non-interactive run fails.
- Default output is `exports/` next to the source, named after the source file.
- Dependencies: `python-docx` (Word) and `PyMuPDF` (PDF). PDF needs a Unicode TrueType font (Segoe UI/Arial/etc. are found automatically; override with `--font`).
- The output is text-checked against the source and a `<output>.export.json` sidecar is written. `--no-verify` skips the check.

## Existing Generic Exporters

`export_excel.py`, `export_markdown.py`, and `package_output.py` remain backward-compatible generic utilities. They are not the canonical Markdown artifact parser layer.

## Supported Baseline

Phase 17 supports the `generic` profile only unless a vendor import contract is independently verified.

```bash
python scripts/export/export_artifact.py artifacts/Test-Scenarios.md --type test-scenarios --format xlsx --output exports/generic/Test-Scenarios.xlsx
python scripts/export/validate_export.py artifacts/Test-Scenarios.md exports/generic/Test-Scenarios.xlsx --type test-scenarios
python scripts/export/export_artifact.py artifacts/Test-Cases.md --type test-cases --format xlsx --output exports/generic/Test-Cases.xlsx
python scripts/export/validate_export.py artifacts/Test-Cases.md exports/generic/Test-Cases.xlsx --type test-cases
```

Canonical rules are defined in `shared/standards/Export.md`.
