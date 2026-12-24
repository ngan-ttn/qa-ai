const ACTION_TYPES = new Set(["click", "fill", "press", "hover", "waitFor"]);

function requireLocator(action) {
  if (!action.locator) {
    return "Runtime action locator was not supplied; selector was not invented";
  }
  return null;
}

export function normalizeActions(raw) {
  if (!raw) return { shared: [], byCheck: {} };
  if (Array.isArray(raw)) return { shared: raw, byCheck: {} };
  const shared = Array.isArray(raw.shared) ? raw.shared : [];
  const byCheck = {};
  for (const [key, value] of Object.entries(raw)) {
    if (key === "shared") continue;
    if (Array.isArray(value)) byCheck[key] = value;
  }
  return { shared, byCheck };
}

export async function executeActions(page, actions) {
  const executed = [];
  for (const action of actions || []) {
    const type = String(action?.type || "").trim();
    if (!ACTION_TYPES.has(type)) {
      return {
        ok: false,
        executed,
        reason: `Unsupported overlay action type: ${type || "<empty>"}`,
      };
    }
    if (type !== "press") {
      const missing = requireLocator(action);
      if (missing) return { ok: false, executed, reason: missing };
    }
    try {
      if (type === "click") await page.locator(action.locator).click();
      else if (type === "fill") {
        if (action.value == null) {
          return { ok: false, executed, reason: "Fill action is missing a runtime value" };
        }
        await page.locator(action.locator).fill(String(action.value));
      } else if (type === "hover") await page.locator(action.locator).hover();
      else if (type === "waitFor") await page.locator(action.locator).waitFor({ state: "visible" });
      else if (type === "press") {
        if (!action.key) return { ok: false, executed, reason: "Press action is missing a key" };
        if (action.locator) await page.locator(action.locator).press(action.key);
        else await page.keyboard.press(action.key);
      }
      executed.push({
        type,
        locator: action.locator || null,
        key: action.key || null,
      });
    } catch (error) {
      return {
        ok: false,
        executed,
        reason: `Overlay action failed: ${error.message}`,
      };
    }
  }
  return { ok: true, executed, reason: null };
}
