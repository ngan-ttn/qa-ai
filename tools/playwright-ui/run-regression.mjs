#!/usr/bin/env node
import { spawn } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    const next = () => argv[++i];
    if (token === "--suite") args.suite = next();
    else if (token === "--baseline") args.baseline = next();
    else if (token === "--url") args.url = next();
    else if (token === "--viewport") args.viewport = next();
    else if (token === "--out") args.out = next();
    else if (token === "--overlay") args.overlay = next();
    else throw new Error(`unknown argument: ${token}`);
  }
  for (const key of ["suite", "baseline", "url", "viewport", "out"]) {
    if (!args[key]) throw new Error(`--${key} is required`);
  }
  return args;
}

const args = parseArgs(process.argv.slice(2));
const root = path.dirname(fileURLToPath(import.meta.url));
const playwrightCli = path.join(root, "node_modules", "@playwright", "test", "cli.js");
const child = spawn(process.execPath, [playwrightCli, "test", "--config", "playwright.config.mjs"], {
  cwd: root,
  stdio: "inherit",
  env: {
    ...process.env,
    QA_UI_SUITE: path.resolve(args.suite),
    QA_UI_BASELINE: path.resolve(args.baseline),
    QA_UI_URL: args.url,
    QA_UI_VIEWPORT: args.viewport,
    QA_UI_OUT: path.resolve(args.out),
    QA_UI_OVERLAY: args.overlay ? path.resolve(args.overlay) : "",
  },
});
child.on("exit", (code) => process.exit(code ?? 1));
