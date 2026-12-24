#!/usr/bin/env node
/**
 * Runtime adapter: open a website and dump observed UI evidence.
 * Expected results stay outside this tool. This dump is observed behavior only.
 */
import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { chromium } from "playwright";

const COMPUTED_PROPS = [
  "display",
  "visibility",
  "opacity",
  "fontFamily",
  "fontSize",
  "fontWeight",
  "lineHeight",
  "letterSpacing",
  "textAlign",
  "color",
  "backgroundColor",
  "paddingTop",
  "paddingRight",
  "paddingBottom",
  "paddingLeft",
  "marginTop",
  "marginRight",
  "marginBottom",
  "marginLeft",
  "gap",
  "borderTopLeftRadius",
  "borderTopRightRadius",
  "borderBottomRightRadius",
  "borderBottomLeftRadius",
  "width",
  "height",
];

function usage(exitCode = 1) {
  const text = `Usage:
  node inspect.mjs --url <url> --viewport <width>x<height> --out <dir> [options]

Options:
  --locator <name>=<selector>   Measure one locator. Repeatable.
  --dump-visible                Dump visible elements with computed CSS. Default: on.
  --no-dump-visible             Skip the visible-element dump.
  --headed                      Launch a visible browser.
  --timeout <ms>                Navigation timeout. Default: 30000.
  --wait-for <selector>         Wait until the selector is visible.
`;
  console.error(text);
  process.exit(exitCode);
}

function parseArgs(argv) {
  const args = {
    locators: [],
    dumpVisible: true,
    headed: false,
    timeout: 30000,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    const next = () => {
      const value = argv[i + 1];
      if (!value || value.startsWith("--")) {
        throw new Error(`missing value for ${token}`);
      }
      i += 1;
      return value;
    };
    if (token === "--help" || token === "-h") usage(0);
    else if (token === "--url") args.url = next();
    else if (token === "--viewport") args.viewport = next();
    else if (token === "--out") args.out = next();
    else if (token === "--locator") args.locators.push(next());
    else if (token === "--dump-visible") args.dumpVisible = true;
    else if (token === "--no-dump-visible") args.dumpVisible = false;
    else if (token === "--headed") args.headed = true;
    else if (token === "--timeout") args.timeout = Number(next());
    else if (token === "--wait-for") args.waitFor = next();
    else throw new Error(`unknown argument: ${token}`);
  }
  if (!args.url || !args.viewport || !args.out) {
    throw new Error("--url, --viewport, and --out are required");
  }
  const match = /^(\d+)x(\d+)$/.exec(args.viewport);
  if (!match) throw new Error("--viewport must look like 1280x720");
  args.width = Number(match[1]);
  args.height = Number(match[2]);
  if (!Number.isFinite(args.timeout) || args.timeout <= 0) {
    throw new Error("--timeout must be a positive number");
  }
  args.parsedLocators = args.locators.map((item) => {
    const splitAt = item.indexOf("=");
    if (splitAt <= 0 || splitAt === item.length - 1) {
      throw new Error(`--locator must look like name=selector, got: ${item}`);
    }
    return { name: item.slice(0, splitAt), selector: item.slice(splitAt + 1) };
  });
  return args;
}

function rgbToHex(value) {
  const rgba = /^rgba\((\d+),\s*(\d+),\s*(\d+),\s*([0-9.]+)\)/i.exec(value || "");
  if (rgba && Number(rgba[4]) === 0) return "transparent";
  const match = /^rgba?\((\d+),\s*(\d+),\s*(\d+)/i.exec(value || "");
  if (!match) return value || "";
  return `#${[match[1], match[2], match[3]]
    .map((part) => Number(part).toString(16).padStart(2, "0"))
    .join("")
    .toUpperCase()}`;
}

async function measureLocator(page, name, selector) {
  const locator = page.locator(selector);
  const count = await locator.count();
  if (count === 0) {
    return { name, selector, found: false, matchCount: 0, visibleCount: 0 };
  }
  const visible = locator.filter({ visible: true });
  const visibleCount = await visible.count();
  if (visibleCount === 0) {
    return { name, selector, found: true, matchCount: count, visibleCount: 0 };
  }
  const handle = visible.first();
  const box = await handle.boundingBox();
  const styles = await handle.evaluate((el, props) => {
    const computed = window.getComputedStyle(el);
    const result = {};
    for (const prop of props) result[prop] = computed[prop];
    return {
      tag: el.tagName.toLowerCase(),
      text: (el.innerText || el.textContent || "").trim().slice(0, 200),
      styles: result,
    };
  }, COMPUTED_PROPS);
  return {
    name,
    selector,
    found: true,
    matchCount: count,
    visibleCount,
    box,
    tag: styles.tag,
    text: styles.text,
    styles: styles.styles,
    colorHex: rgbToHex(styles.styles.color),
    backgroundHex: rgbToHex(styles.styles.backgroundColor),
  };
}

async function dumpVisible(page) {
  return page.evaluate((props) => {
    const nodes = Array.from(document.querySelectorAll("body *"));
    const visible = [];
    for (const el of nodes) {
      if (visible.length >= 200) break;
      const style = window.getComputedStyle(el);
      if (style.display === "none" || style.visibility === "hidden" || Number(style.opacity) === 0) {
        continue;
      }
      const rect = el.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) continue;
      const text = (el.innerText || "").trim().replace(/\s+/g, " ").slice(0, 120);
      const computed = {};
      for (const prop of props) computed[prop] = style[prop];
      visible.push({
        tag: el.tagName.toLowerCase(),
        id: el.id || "",
        className: typeof el.className === "string" ? el.className : "",
        text,
        box: {
          x: Math.round(rect.x),
          y: Math.round(rect.y),
          width: Math.round(rect.width),
          height: Math.round(rect.height),
        },
        styles: computed,
      });
    }
    return visible;
  }, COMPUTED_PROPS);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const outDir = path.resolve(args.out);
  await mkdir(outDir, { recursive: true });

  const browser = await chromium.launch({ headless: !args.headed });
  const context = await browser.newContext({
    viewport: { width: args.width, height: args.height },
    deviceScaleFactor: 1,
  });
  const page = await context.newPage();
  try {
    await page.goto(args.url, { waitUntil: "networkidle", timeout: args.timeout });
    if (args.waitFor) {
      await page.locator(args.waitFor).first().waitFor({ state: "visible", timeout: args.timeout });
    }

    const screenshotPath = path.join(outDir, "viewport.png");
    await page.screenshot({ path: screenshotPath, fullPage: false });

    const locators = [];
    for (const item of args.parsedLocators) {
      locators.push(await measureLocator(page, item.name, item.selector));
    }

    const payload = {
      role: "observed-ui",
      oracle: false,
      capturedAt: new Date().toISOString(),
      url: page.url(),
      title: await page.title(),
      viewport: { width: args.width, height: args.height },
      screenshot: "viewport.png",
      visibleText: (await page.locator("body").innerText()).trim(),
      locators,
      visibleElements: args.dumpVisible ? await dumpVisible(page) : [],
    };
    const jsonPath = path.join(outDir, "inspect.json");
    await writeFile(jsonPath, `${JSON.stringify(payload, null, 2)}\n`, "utf8");
    console.log(`PASS: observed UI dump written to ${jsonPath}`);
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(`FAIL: ${error.message}`);
  process.exit(1);
});
