export function parseTableAfterHeading(text, heading) {
  const lines = text.split(/\r?\n/);
  const headingIndex = lines.findIndex((line) => line.trim() === heading);
  if (headingIndex < 0) {
    throw new Error(`missing canonical heading: ${heading}`);
  }
  for (let idx = headingIndex + 1; idx < lines.length; idx += 1) {
    if (lines[idx].startsWith("## ") && idx > headingIndex + 1) break;
    if (lines[idx].trim().startsWith("|")) {
      return parseTable(lines, idx);
    }
  }
  throw new Error(`missing canonical table under ${heading}`);
}

function splitRow(line) {
  const trimmed = line.trim().replace(/^\|/, "").replace(/\|$/, "");
  return trimmed.split("|").map((cell) => cell.trim());
}

function parseTable(lines, start) {
  const headers = splitRow(lines[start]);
  const rows = [];
  for (let idx = start + 2; idx < lines.length; idx += 1) {
    if (!lines[idx].trim().startsWith("|")) break;
    const cells = splitRow(lines[idx]);
    const row = {};
    headers.forEach((header, index) => {
      row[header] = cells[index] ?? "";
    });
    rows.push(row);
  }
  return { headers, rows };
}

export function fieldMap(rows) {
  const map = {};
  for (const row of rows) {
    map[row.Field] = row.Value;
  }
  return map;
}
