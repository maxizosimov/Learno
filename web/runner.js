// Runs solutions in a Pyodide worker. Every run gets a fresh worker, so nothing leaks
// between runs and an infinite loop can be killed. The next worker is loaded ahead of time.
const TIME_LIMIT_MS = 10_000;

let next;

function startWorker() {
  const worker = new Worker(new URL("worker.js", import.meta.url), { type: "module" });
  const ready = new Promise((resolve, reject) => {
    worker.onmessage = ({ data }) => {
      if (data.type === "ready") resolve();
      else reject(new Error(data.message));
    };
    worker.onerror = (e) => reject(new Error(e.message || "the Python worker failed to start"));
  });
  ready.catch(() => {}); // reported by whoever awaits it
  return { worker, ready };
}

/** Start loading Python now. Resolves once it can run code. */
export function warmUp() {
  next ??= startWorker();
  return next.ready;
}

/** Run `code` and return a verdict. `problem.metaText` and `problem.testsText` are the raw files. */
export const runSolution = (code, problem, includeHidden) =>
  run({ code, meta: problem.metaText, tests: problem.testsText, includeHidden });

/** Run a real-world exercise: `files` is { name: text } and `tests` is { visible, hidden }. */
export const runExercise = (files, tests, includeHidden) =>
  run({ files: JSON.stringify(files), tests: JSON.stringify(tests), includeHidden });

async function run(message) {
  const ready = warmUp();
  const { worker } = next;
  next = undefined;
  try {
    await ready; // the time limit doesn't include loading Python
    return await new Promise((resolve) => {
      const fail = (status, message) =>
        resolve({ status, message, cases: [], passed: 0, total: 0, runtime_ms: null });
      const timer = setTimeout(
        () => fail("Time Limit Exceeded", `Your code ran longer than ${TIME_LIMIT_MS / 1000}s.`),
        TIME_LIMIT_MS
      );
      const crash = (message) => {
        clearTimeout(timer);
        fail("Runtime Error", `Python crashed: ${message}`);
      };
      worker.onmessage = ({ data }) => {
        if (data.type !== "result") return crash(data.message);
        clearTimeout(timer);
        resolve(JSON.parse(data.result));
      };
      worker.onerror = (e) => crash(e.message || "unknown error");
      worker.postMessage(message);
    });
  } finally {
    worker.terminate();
    warmUp();
  }
}
