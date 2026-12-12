import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
const {loadPyodide} = await import('./python/pyodide.mjs');
const py = await loadPyodide({indexURL: resolve('python') + '/'});
process.stdout.write("[[python-ready]]\n");
const code = await readFile('experiment.py','utf8');
try {
  await py.runPythonAsync(code);
} catch(e) {
  process.stderr.write(String(e) + '\n');
  process.exitCode = 1;
}
