export const COMPUTED_PROPS = [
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
  "width",
  "height",
];

export function rgbToHex(value) {
  const rgba = /^rgba\((\d+),\s*(\d+),\s*(\d+),\s*([0-9.]+)\)/i.exec(value || "");
  if (rgba && Number(rgba[4]) === 0) return "transparent";
  const match = /^rgba?\((\d+),\s*(\d+),\s*(\d+)/i.exec(value || "");
  if (!match) return (value || "").trim();
  return `#${[match[1], match[2], match[3]]
    .map((part) => Number(part).toString(16).padStart(2, "0"))
    .join("")
    .toUpperCase()}`;
}

export async function measureLocator(page, selector) {
  const locator = page.locator(selector);
  const count = await locator.count();
  if (count === 0) {
    return { found: false, matchCount: 0, visibleCount: 0 };
  }
  const visible = locator.filter({ visible: true });
  const visibleCount = await visible.count();
  if (visibleCount === 0) {
    return { found: true, matchCount: count, visibleCount: 0 };
  }
  const handle = visible.first();
  const box = await handle.boundingBox();
  const measured = await handle.evaluate((el, props) => {
    const computed = window.getComputedStyle(el);
    const styles = {};
    for (const prop of props) styles[prop] = computed[prop];
    return {
      tag: el.tagName.toLowerCase(),
      text: (el.innerText || el.textContent || "").trim(),
      styles,
    };
  }, COMPUTED_PROPS);
  return {
    found: true,
    matchCount: count,
    visibleCount,
    box,
    tag: measured.tag,
    text: measured.text,
    styles: measured.styles,
    colorHex: rgbToHex(measured.styles.color),
    backgroundHex: rgbToHex(measured.styles.backgroundColor),
  };
}
