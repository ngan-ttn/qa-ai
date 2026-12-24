import { readFile } from "node:fs/promises";
import path from "node:path";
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
    expected: row["Expected Result"],
    traceability: row["Traceability"],
  }));
}

export async function loadBaseline(baselinePath) {
  const text = await readFile(baselinePath, "utf8");
  const { rows } = parseTableAfterHeading(text, "## Baseline Inputs");
  return fieldMap(rows);
}

export async function loadOverlay(overlayPath) {
  if (!overlayPath) return { locators: {}, properties: {}, visualTolerance: null };
  return JSON.parse(await readFile(overlayPath, "utf8"));
}

export function resolveMaybe(baseDir, maybePath) {
  if (!maybePath || maybePath === "Unknown") return null;
  return path.isAbsolute(maybePath) ? maybePath : path.resolve(baseDir, maybePath);
}
