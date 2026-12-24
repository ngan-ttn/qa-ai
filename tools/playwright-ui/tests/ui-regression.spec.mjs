import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { test } from "@playwright/test";
import { executeActions } from "../lib/actions.mjs";
import { compareExact, compareScreenshots, observedForCheck } from "../lib/compare.mjs";
import { loadBaseline, loadOverlay, loadUiSuite, resolveMaybe } from "../lib/load-run.mjs";
import { measureLocator } from "../lib/measure.mjs";

function requiredEnv(name) {
  const value = process.env[name];
  if (!value) throw new Error(`missing environment variable ${name}`);
  return value;
}

function resultBase(check) {
  return {
    id: check.id,
    screen: check.screen,
    element: check.element,
    checkType: check.checkType,
    viewportState: check.viewportState,
    preconditions: check.preconditions,
    steps: check.steps,
    parsedSteps: check.parsedSteps,
    oracle: check.expected,
    traceability: check.traceability,
  };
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
  const executedActions = [];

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
        ...resultBase(check),
        observed: "Design baseline is not Approved",
        status: "Blocked",
        evidence: "Blocked: baseline approval missing",
      });
    }
  } else {
    await page.setViewportSize({ width: Number(match[1]), height: Number(match[2]) });
    await page.goto(url, { waitUntil: "networkidle" });

    const sharedRun = await executeActions(page, overlay.actions.shared);
    executedActions.push(...sharedRun.executed.map((item) => ({ scope: "shared", ...item })));
    if (!sharedRun.ok) {
      for (const check of suite) {
        results.push({
          ...resultBase(check),
          observed: sharedRun.reason,
          status: "Blocked",
          evidence: `Blocked: ${sharedRun.reason}`,
        });
      }
    } else {
      const screenshotPath = path.join(outDir, "actual.png");
      await page.screenshot({ path: screenshotPath, fullPage: false });

      for (const check of suite) {
        const checkActions = overlay.actions.byCheck[check.id] || [];
        const checkRun = await executeActions(page, checkActions);
        executedActions.push(...checkRun.executed.map((item) => ({ scope: check.id, ...item })));
        if (!checkRun.ok) {
          results.push({
            ...resultBase(check),
            observed: checkRun.reason,
            status: "Blocked",
            evidence: `Blocked: ${checkRun.reason}`,
          });
          continue;
        }

        let evidencePath = screenshotPath;
        if (checkActions.length) {
          evidencePath = path.join(outDir, `${check.id}.png`);
          await page.screenshot({ path: evidencePath, fullPage: false });
        }

        const locator = overlay.locators?.[check.id];
        const property = overlay.properties?.[check.id];
        if (!locator) {
          results.push({
            ...resultBase(check),
            observed: "Runtime locator was not supplied; selector was not invented",
            status: "Blocked",
            evidence: "Blocked: missing runtime locator",
          });
          continue;
        }
        const measurement = await measureLocator(page, locator);
        const observed = observedForCheck({ ...check, property }, measurement);
        if (!measurement.found || !measurement.visibleCount || !observed) {
          results.push({
            ...resultBase(check),
            observed: "Confirmed design value could not be measured",
            status: "Blocked",
            evidence: evidencePath,
          });
          continue;
        }
        const pass = compareExact(check.expected, observed);
        results.push({
          ...resultBase(check),
          observed,
          status: pass ? "Pass" : "Fail",
          evidence: evidencePath,
          measurement,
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
            executedActions,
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
  }

  await writeFile(path.join(outDir, "console.json"), `${JSON.stringify(consoleErrors, null, 2)}\n`);
  await writeFile(path.join(outDir, "network.json"), `${JSON.stringify(networkErrors, null, 2)}\n`);
  await writeFile(
    path.join(outDir, "results.json"),
    `${JSON.stringify({ role: "observed-ui", oracleUnchanged: true, executedActions, results }, null, 2)}\n`,
  );
});
