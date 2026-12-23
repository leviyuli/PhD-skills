/**
 * node source_data.mjs panels.json output-dir [--node-modules path/to/node_modules]
 *
 * Supply a JSON array in final panel order. Each rows matrix starts with plain
 * column headers and contains the values used for that plot. Use null for gaps.
 * Example of the input structure (illustrative values only):
 * [{"panel":"P1a","rows":[["E / V","A, I / mA"],[0.2,0],[0.3,null]]}]
 *
 * Requires Node.js and @oai/artifact-tool. Writes only new P<number>.xlsx files.
 */
import { access, copyFile, mkdir, mkdtemp, readFile, rmdir, unlink } from 'node:fs/promises';
import { constants } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { parseArgs } from 'node:util';

const { positionals, values } = parseArgs({
  options: { 'node-modules': { type: 'string' } },
  allowPositionals: true,
});
if (positionals.length !== 2) {
  throw new Error('Usage: node source_data.mjs panels.json output-dir [--node-modules DIR]');
}
const [input, directory] = positionals;
const panels = JSON.parse((await readFile(input, 'utf8')).replace(/^\uFEFF/, ''));
if (!Array.isArray(panels) || !panels.length) throw new Error('Expected a nonempty array of panels.');

const pages = new Map();
for (const { panel, rows } of panels) {
  const match = /^(P[1-9]\d*)[a-z]+$/.exec(panel);
  if (typeof panel !== 'string' || !match || panel.length > 31) throw new Error(`Invalid panel ID: ${panel}`);
  const page = match[1];
  if (!pages.has(page)) pages.set(page, new Map());
  if (pages.get(page).has(panel)) throw new Error(`Duplicate panel: ${panel}`);
  if (!Array.isArray(rows) || rows.length < 2 || !Array.isArray(rows[0]) ||
      !rows[0].length || !rows[0].every(h => typeof h === 'string' && h.trim())) {
    throw new Error(`${panel} needs a header row and observations.`);
  }
  const width = rows[0].length;
  if (width > 16384 || rows.length > 1048576) throw new Error(`${panel} exceeds Excel's sheet limits.`);
  for (const [i, row] of rows.entries()) {
    if (!Array.isArray(row) || row.length !== width) {
      throw new Error(`${panel} row ${i + 1} must have ${width} cells. Use null for missing values.`);
    }
    for (const value of row) {
      if (value === null || Number.isFinite(value)) continue;
      if (typeof value !== 'string' || value.length > 32767 || value.startsWith('=')) {
        throw new Error(`${panel} row ${i + 1} needs literal text, finite numbers or null.`);
      }
    }
  }
  pages.get(page).set(panel, rows);
}

const modules = values['node-modules'] ?? process.env.RUNTIME_NODE_MODULES;
const require = createRequire(modules ? path.resolve(modules, '..', 'source_data.mjs') : import.meta.url);
const { Workbook, SpreadsheetFile } = await import(pathToFileURL(require.resolve('@oai/artifact-tool')));
const filename = page => path.join(directory, `${page}.xlsx`);
await mkdir(directory, { recursive: true });
for (const page of pages.keys()) {
  try {
    await access(filename(page));
  } catch (error) {
    if (error.code === 'ENOENT') continue;
    throw error;
  }
  throw new Error(`${filename(page)} already exists. Choose a fresh output directory.`);
}
for (const [page, sheets] of pages) {
  const workbook = Workbook.create();
  for (const [panel, rows] of sheets) {
    const sheet = workbook.worksheets.add(panel);
    sheet.getRangeByIndexes(0, 0, rows.length, rows[0].length).values = rows;
  }
  const file = await SpreadsheetFile.exportXlsx(workbook);
  // Keep the exporter's inspection sidecar out of the delivered source data.
  const staging = await mkdtemp(path.join(directory, '.workbook-'));
  const draft = path.join(staging, `${page}.xlsx`);
  try {
    await file.save(draft);
    await copyFile(draft, filename(page), constants.COPYFILE_EXCL);
  } finally {
    for (const item of [draft, draft + '.inspect.ndjson']) {
      await unlink(item).catch(error => { if (error.code !== 'ENOENT') throw error; });
    }
    await rmdir(staging);
  }
  console.log(filename(page), [...sheets.keys()].join(', '));
}
