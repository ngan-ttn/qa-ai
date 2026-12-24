import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { test } from "@playwright/test";
import { compareExact, compareScreenshots, observedForCheck } from "../lib/compare.mjs";
import { loadBaseline, loadOverlay, loadUiSuite, resolveMaybe } from "../lib/load-run.mjs";
import { measureLocator } from "../lib/measure.mjs";

function requiredEnv(name) {
  const value = process.env[name];
  if (!value) throw new Error(`missing environment variable ${name}`);
  return value;
}

test("approved UI suite regression", async ({ page }) => {
  const suitePath = requiredEnv("QA_UI_SUITE");
  const baselinePath = requiredEnv("QA_UI_BASELINE");
  const outDir = path.resolve(requiredEnv("QA_UI_OUT"));
  const url = requiredEnv("QA_UI_URL");
  const viewport = requiredEnv("QA_UI_VIEWPORT");
  const overlayPath = process.env.QA_UI_OVERLAY || "";
  const match = /^(\d+)x(\d+)$/.exec(viewport);
  if (!match) throw new Error("QA_UI_VIEWPORT must look like 1280x720");

  await mkdir(outDir, { recursive: true });
  const suite = await loadUiSuite(suitePath);
  const baseline = await loadBaseline(baselinePath);
  const overlay = await loadOverlay(overlayPath);
  const results = [];
  const consoleErrors = [];
  const networkErrors = [];

  page.on("console", (msg) => {
    if (msg.type() === "error") consoleErrors.push(msg.text());
  });
  page.on("pageerror", (error) => consoleErrors.push(error.message));
  page.on("response", (response) => {
    if (response.status() >= 400) {
      networkErrors.push({ url: response.url(), status: response.status() });
    }
  });
  page.on("requestfailed", (request) => {
    networkErrors.push({ url: request.url(), status: "failed", error: request.failure()?.errorText || "" });
  });

  if (baseline["Approval Status"] !== "Approved") {
    for (const check of suite) {
      results.push({
        id: check.id,
        screen: check.screen,
        element: check.element,
        checkType: check.checkType,
        viewportState: check.viewportState,
        oracle: check.expected,
        observed: "Design baseline is not Approved",
        status: "Blocked",
        evidence: "Blocked: baseline approval missing",
        traceability: check.traceability,
      });
    }
  } else {
    await page.setViewportSize({ width: Number(match[1]), height: Number(match[2]) });
    await page.goto(url, { waitUntil: "networkidle" });
    const screenshotPath = path.join(outDir, "actual.png");
    await page.screenshot({ path: screenshotPath, fullPage: false });

    for (const check of suite) {
      const locator = overlay.locators?.[check.id];
      const property = overlay.properties?.[check.id];
      if (!locator) {
        results.push({
          id: check.id,
          screen: check.screen,
          element: check.element,
          checkType: check.checkType,
          viewportState: check.viewportState,
          oracle: check.expected,
          observed: "Runtime locator was not supplied; selector was not invented",
          status: "Blocked",
          evidence: "Blocked: missing runtime locator",
          traceability: check.traceability,
        });
        continue;
      }
      const measurement = await measureLocator(page, locator);
      const observed = observedForCheck({ ...check, property }, measurement);
      if (!measurement.found || !measurement.visibleCount || !observed) {
        results.push({
          id: check.id,
          screen: check.screen,
          element: check.element,
          checkType: check.checkType,
          viewportState: check.viewportState,
          oracle: check.expected,
          observed: "Confirmed design value could not be measured",
          status: "Blocked",
          evidence: screenshotPath,
          traceability: check.traceability,
        });
        continue;
      }
      const pass = compareExact(check.expected, observed);
      results.push({
        id: check.id,
        screen: check.screen,
        element: check.element,
        checkType: check.checkType,
        viewportState: check.viewportState,
        oracle: check.expected,
        observed,
        status: pass ? "Pass" : "Fail",
        evidence: screenshotPath,
        measurement,
        traceability: check.traceability,
      });
    }

    const baselineShot = resolveMaybe(path.dirname(baselinePath), baseline["Baseline Screenshot"]);
    const screenshotComparison = await compareScreenshots(
      screenshotPath,
      baselineShot,
      path.join(outDir, "diff.png"),
      overlay.visualTolerance ?? null,
    );

    await writeFile(path.join(outDir, "console.json"), `${JSON.stringify(consoleErrors, null, 2)}\n`);
    await writeFile(path.join(outDir, "network.json"), `${JSON.stringify(networkErrors, null, 2)}\n`);
    await writeFile(
      path.join(outDir, "results.json"),
      `${JSON.stringify(
        {
          role: "observed-ui",
          oracleUnchanged: true,
          url,
          viewport,
          baselineStatus: baseline["Approval Status"],
          screenshotComparison,
          consoleErrors,
          networkErrors,
          results,
        },
        null,
        2,
      )}\n`,
    );
    return;
  }

  await writeFile(path.join(outDir, "console.json"), `${JSON.stringify(consoleErrors, null, 2)}\n`);
  await writeFile(path.join(outDir, "network.json"), `${JSON.stringify(networkErrors, null, 2)}\n`);
  await writeFile(
    path.join(outDir, "results.json"),
    `${JSON.stringify({ role: "observed-ui", oracleUnchanged: true, results }, null, 2)}\n`,
  );
});
