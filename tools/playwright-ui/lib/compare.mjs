import { readFile } from "node:fs/promises";
import { PNG } from "pngjs";
import pixelmatch from "pixelmatch";
import { rgbToHex } from "./measure.mjs";

function normalize(value) {
  return String(value ?? "")
    .trim()
    .replace(/\s+/g, " ");
}

function normalizeCss(value) {
  const text = normalize(value);
  if (!text) return "";
  if (text.startsWith("#")) return text.toUpperCase();
  if (/^rgba?\(/i.test(text)) return rgbToHex(text);
  return text.toLowerCase();
}

export function compareExact(oracle, observed) {
  return normalizeCss(oracle) === normalizeCss(observed);
}

export function observedForCheck(check, measurement) {
  const property = check.property || "";
  if (!measurement?.found || !measurement.visibleCount) {
    return "";
  }
  if (property === "text" || check.checkType === "Copy") return measurement.text;
  if (property === "color") return measurement.colorHex;
  if (property === "backgroundColor") return measurement.backgroundHex;
  if (property === "width") return `${Math.round(measurement.box?.width ?? 0)}px`;
  if (property === "height") return `${Math.round(measurement.box?.height ?? 0)}px`;
  if (property && measurement.styles?.[property] != null) {
    return measurement.styles[property];
  }
  if (check.checkType === "Visibility") return measurement.visibleCount > 0 ? "visible" : "hidden";
  return measurement.text;
}

export async function compareScreenshots(actualPath, baselinePath, diffPath, tolerance) {
  if (!baselinePath) {
    return {
      compared: false,
      reason: "No approved baseline screenshot was supplied",
      mismatchRatio: null,
      failFromPixels: false,
    };
  }
  const actual = PNG.sync.read(await readFile(actualPath));
  const baseline = PNG.sync.read(await readFile(baselinePath));
  const width = Math.min(actual.width, baseline.width);
  const height = Math.min(actual.height, baseline.height);
  const diff = new PNG({ width, height });
  const mismatched = pixelmatch(actual.data, baseline.data, diff.data, width, height, {
    threshold: 0.1,
  });
  const { writeFile } = await import("node:fs/promises");
  await writeFile(diffPath, PNG.sync.write(diff));
  const mismatchRatio = mismatched / (width * height);
  const hasTolerance = typeof tolerance === "number" && Number.isFinite(tolerance);
  return {
    compared: true,
    mismatchedPixels: mismatched,
    mismatchRatio,
    failFromPixels: hasTolerance ? mismatchRatio > tolerance : false,
    reason: hasTolerance
      ? `Pixel mismatch ratio ${mismatchRatio}`
      : "Screenshot comparison recorded as evidence only; no project visual tolerance was supplied",
  };
}
