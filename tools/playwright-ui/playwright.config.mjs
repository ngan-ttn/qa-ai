import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  timeout: 60000,
  fullyParallel: false,
  reporter: [["list"]],
  use: {
    headless: true,
    viewport: null,
    screenshot: "off",
    trace: "off",
  },
});
