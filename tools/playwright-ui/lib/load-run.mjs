import { readFile } from "node:fs/promises";
import path from "node:path";
import { normalizeActions } from "./actions.mjs";
import { fieldMap, parseTableAfterHeading } from "./markdown-table.mjs";

const UI_HEADERS = [
  "UI Test ID",
  "Screen / Frame",
  "Element / Component",
  "Check Type",
  "Viewport / State",
  "Preconditions / Setup",
  "Test Steps",
  "Expected Result",
  "Priority",
  "Traceability",
];

export async function loadUiSuite(suitePath) {
  const text = await readFile(suitePath, "utf8");
  const { headers, rows } = parseTableAfterHeading(text, "## UI Tests");
  if (headers.join("|") !== UI_HEADERS.join("|")) {
    throw new Error(`noncanonical UI Tests headers: ${headers.join(", ")}`);
  }
  return rows.map((row) => ({
    id: row["UI Test ID"],
    screen: row["Screen / Frame"],
    element: row["Element / Component"],
    checkType: row["Check Type"],
    viewportState: row["Viewport / State"],
    preconditions: row["Preconditions / Setup"],
    steps: row["Test Steps"],
    parsedSteps: parseTestSteps(row["Test Steps"]),
    expected: row["Expected Result"],
    traceability: row["Traceability"],
  }));
}

export function parseTestSteps(text) {
  return String(text || "")
    .split(/<br\s*\/?>/i)
    .map((step) => step.replace(/^\s*\d+\.\s*/, "").trim())
    .filter(Boolean);
}

export async function loadBaseline(baselinePath) {
  const text = await readFile(baselinePath, "utf8");
  const { rows } = parseTableAfterHeading(text, "## Baseline Inputs");
  return fieldMap(rows);
}

export async function loadOverlay(overlayPath) {
  if (!overlayPath) {
    return {
      locators: {},
      properties: {},
      visualTolerance: null,
      actions: { shared: [], byCheck: {} },
    };
  }
  const raw = JSON.parse(await readFile(overlayPath, "utf8"));
  return {
    locators: raw.locators || {},
    properties: raw.properties || {},
    visualTolerance: raw.visualTolerance ?? null,
    actions: normalizeActions(raw.actions),
  };
}

export function resolveMaybe(baseDir, maybePath) {
  if (!maybePath || maybePath === "Unknown") return null;
  return path.isAbsolute(maybePath) ? maybePath : path.resolve(baseDir, maybePath);
}
