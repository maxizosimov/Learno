// Runs Python (Pyodide) off the main thread. Each worker handles one run, then runner.js replaces it.
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.28.3/full/pyodide.mjs";

let runJson;

self.onmessage = ({ data }) => {
  try {
    const result = runJson(data.code, data.meta, data.tests, data.includeHidden);
    self.postMessage({ type: "result", result });
  } catch (err) {
    // Python itself crashed (e.g. stack overflow), so the harness couldn't report it.
    self.postMessage({ type: "crash", message: String(err?.message ?? err).slice(-2000) });
  }
};

try {
  const [{ loadPyodide }, source] = await Promise.all([
    import(PYODIDE_URL),
    fetch(new URL("harness.py", import.meta.url)).then((res) => {
      if (!res.ok) throw new Error(`harness.py: HTTP ${res.status}`);
      return res.text();
    }),
  ]);
  const pyodide = await loadPyodide();
  pyodide.runPython(source);
  runJson = pyodide.globals.get("run_json");
  self.postMessage({ type: "ready" });
} catch (err) {
  self.postMessage({ type: "load-error", message: String(err?.message ?? err) });
}
