// Runs Python (Pyodide) off the main thread. Each worker handles one run, then runner.js replaces it.
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.28.3/full/pyodide.mjs";

let runSolution, runExercise;

self.onmessage = ({ data }) => {
  try {
    const result = data.files
      ? runExercise(data.files, data.tests, data.includeHidden)
      : runSolution(data.code, data.meta, data.tests, data.includeHidden);
    self.postMessage({ type: "result", result });
  } catch (err) {
    // Python itself crashed (e.g. stack overflow), so the harness couldn't report it.
    self.postMessage({ type: "crash", message: String(err?.message ?? err).slice(-2000) });
  }
};

try {
  const getText = async (file) => {
    const res = await fetch(new URL(file, import.meta.url));
    if (!res.ok) throw new Error(`${file}: HTTP ${res.status}`);
    return res.text();
  };
  const [{ loadPyodide }, harness, workspace] = await Promise.all([
    import(PYODIDE_URL),
    getText("harness.py"),
    getText("workspace.py"),
  ]);
  const pyodide = await loadPyodide();
  // Separate namespaces, so the two files can't overwrite each other's names.
  const load = (source, entry) => {
    const globals = pyodide.toPy({ __name__: "runner" });
    pyodide.runPython(source, { globals });
    return globals.get(entry);
  };
  runSolution = load(harness, "run_json");
  runExercise = load(workspace, "run_exercise_json");
  self.postMessage({ type: "ready" });
} catch (err) {
  self.postMessage({ type: "load-error", message: String(err?.message ?? err) });
}
