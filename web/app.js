import { initCoach, openCoach, resetCoach } from "./coach.js";
import { renderMarkdown } from "./markdown.js";
import { getProblem, listProblems } from "./problems.js";
import { runSolution, warmUp } from "./runner.js";

const $ = (id) => document.getElementById(id);
const MAX_SHOW = 300; // truncate huge inputs/outputs in the results panel

let editor;
let current; // the loaded problem
let lastRun; // { code, result } of the latest run of this problem, for the coach
let busy = false;
let loads = 0; // ignores a slow problem load if you've picked another one since

// ---- drafts: your code is saved per problem in the browser ----
const draftKey = (slug) => `learno:draft:${slug}`;
function loadDraft(slug) {
  try { return localStorage.getItem(draftKey(slug)); } catch { return null; }
}
function saveDraft(slug, code) {
  try { localStorage.setItem(draftKey(slug), code); } catch {}
}

// ---- submissions: the latest ones are kept in the browser ----
const SUBMISSIONS_KEY = "learno:submissions";
const MAX_SUBMISSIONS = 200;
function saveSubmission(slug, code, { status, passed, total, runtime_ms }) {
  try {
    const all = JSON.parse(localStorage.getItem(SUBMISSIONS_KEY) ?? "[]");
    all.push({ slug, time: Date.now(), status, passed, total, runtime_ms, code });
    localStorage.setItem(SUBMISSIONS_KEY, JSON.stringify(all.slice(-MAX_SUBMISSIONS)));
    return true;
  } catch {
    return false;
  }
}

// ---- editor ----
require.config({ paths: { vs: "https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.45.0/min/vs" } });
// Monaco's web workers can't load cross-origin directly; proxy them through a data: URL.
window.MonacoEnvironment = {
  getWorkerUrl: () =>
    "data:text/javascript;charset=utf-8," +
    encodeURIComponent(
      `self.MonacoEnvironment={baseUrl:"https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.45.0/min/"};` +
        `importScripts("https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.45.0/min/vs/base/worker/workerMain.js");`
    ),
};

require(["vs/editor/editor.main"], async () => {
  editor = monaco.editor.create($("editor"), {
    language: "python",
    theme: "vs-dark",
    fontSize: 14,
    minimap: { enabled: false },
    automaticLayout: true,
    tabSize: 4,
    scrollBeyondLastLine: false,
  });
  editor.onDidChangeModelContent(() => current && saveDraft(current.slug, editor.getValue()));
  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => execute("run"));
  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter, () => execute("submit"));
  await init();
});

// ---- problems ----
async function init() {
  initCoach(() => ({ problem: current, code: editor.getValue(), lastRun }));
  if (!$("coach-panel").hidden) openCoach(); // the tab was opened while the editor was loading
  loadPython();
  try {
    const problems = await listProblems();
    const select = $("problem-select");
    const groups = new Map();
    for (const p of problems) {
      const name = p.category ?? "Other";
      if (!groups.has(name)) groups.set(name, Object.assign(document.createElement("optgroup"), { label: name }));
      groups.get(name).append(new Option(`${p.title} (${p.difficulty})`, p.slug));
    }
    select.replaceChildren(...groups.values());
    const fromHash = location.hash.slice(1);
    if (problems.some((p) => p.slug === fromHash)) select.value = fromHash;
    select.onchange = () => loadProblem(select.value);
    if (problems.length) await loadProblem(select.value);
  } catch (err) {
    showFailure("Couldn't load the problems", err);
  }
}

async function loadProblem(slug) {
  const id = ++loads;
  let problem;
  try {
    problem = await getProblem(slug);
  } catch (err) {
    if (id !== loads) return;
    if (current) $("problem-select").value = current.slug;
    showFailure("Couldn't load that problem", err);
    return;
  }
  if (id !== loads) return;
  current = problem;
  lastRun = undefined;
  location.hash = slug;
  $("title").textContent = current.title;
  $("meta").innerHTML =
    `<span class="tag ${current.difficulty}">${current.difficulty}</span>` +
    (current.tags ?? []).map((t) => `<span class="tag">${escapeHtml(t)}</span>`).join("");
  $("description").innerHTML = renderMarkdown(current.description);
  editor.setValue(loadDraft(slug) ?? current.starterCode);
  clearResults();
  resetCoach();
  updateButtons();
}

async function loadPython() {
  try {
    await warmUp();
    $("python-status").textContent = "";
  } catch {
    $("python-status").textContent = "Python didn't load. Press Run to try again.";
  }
}

// ---- side panel ----
function showTab(name) {
  for (const tab of ["problem", "coach"]) {
    $(`${tab}-panel`).hidden = tab !== name;
    $(`${tab}-tab`).classList.toggle("active", tab === name);
    $(`${tab}-tab`).setAttribute("aria-pressed", tab === name);
  }
  if (name === "coach" && editor) openCoach();
}
$("problem-tab").onclick = () => showTab("problem");
$("coach-tab").onclick = () => showTab("coach");

$("reset-btn").onclick = () => {
  if (current && confirm("Replace your code with the starter code?")) editor.setValue(current.starterCode);
};
$("run-btn").onclick = () => execute("run");
$("submit-btn").onclick = () => execute("submit");

// ---- run / submit ----
async function execute(kind) {
  if (!current || busy) return;
  const problem = current;
  const code = editor.getValue();
  busy = true;
  updateButtons();
  clearResults();
  $("status").textContent = kind === "run" ? "Running…" : "Submitting…";
  try {
    const result = await runSolution(code, problem, kind === "submit");
    $("python-status").textContent = "";
    const saved = kind === "run" || saveSubmission(problem.slug, code, result);
    if (problem === current) {
      lastRun = { code, result };
      showResults(result, kind);
      if (!saved) $("summary").textContent += " (not saved: browser storage is full or blocked)";
    }
  } catch (err) {
    if (problem === current) showFailure("Couldn't load Python. Check your internet connection.", err);
  } finally {
    busy = false;
    updateButtons();
  }
}

function updateButtons() {
  ["run-btn", "submit-btn"].forEach((id) => ($(id).disabled = busy || !current));
}

function showFailure(text, err) {
  clearResults();
  $("status").textContent = text;
  $("status").className = "bad";
  $("case-detail").innerHTML = `<pre class="error">${escapeHtml(err.message)}</pre>`;
}

function clearResults() {
  $("status").textContent = "Run your code to see results.";
  $("status").className = "";
  $("summary").textContent = "";
  $("case-tabs").innerHTML = "";
  $("case-detail").innerHTML = "";
}

function showResults(r, kind) {
  clearResults();
  $("status").textContent = r.status;
  $("status").className = r.status === "Accepted" ? "ok" : "bad";

  if (r.message) {
    $("case-detail").innerHTML = `<pre class="error">${escapeHtml(r.message)}</pre>`;
    return;
  }
  const parts = [`${r.passed} / ${r.total} test cases passed`];
  if (r.runtime_ms != null) parts.push(`Runtime: ${formatMs(r.runtime_ms)}`);
  $("summary").textContent = parts.join(" · ");

  // On submit, like LeetCode: show only the first failing case (or nothing extra if all pass).
  let cases = r.cases.map((c, i) => ({ ...c, n: i + 1 }));
  if (kind === "submit") {
    const firstFail = cases.find((c) => !c.passed);
    cases = firstFail ? [firstFail] : [];
  }
  cases.forEach((c, i) => {
    const b = document.createElement("button");
    b.textContent = `Case ${c.n}`;
    b.className = c.passed ? "pass" : "fail";
    b.onclick = () => selectCase(cases, i);
    $("case-tabs").appendChild(b);
  });
  if (cases.length) selectCase(cases, Math.max(0, cases.findIndex((c) => !c.passed)));
}

function selectCase(cases, i) {
  [...$("case-tabs").children].forEach((b, j) => b.classList.toggle("active", i === j));
  const c = cases[i];
  let html = "";
  for (const [k, v] of Object.entries(c.input)) {
    html += `<div class="label">${escapeHtml(k)} =</div><pre>${escapeHtml(show(v))}</pre>`;
  }
  if (c.error) {
    html += `<div class="label">Error</div><pre class="error">${escapeHtml(c.error)}</pre>`;
  } else {
    html += `<div class="label">Output</div><pre>${escapeHtml(show(c.output))}</pre>`;
  }
  html += `<div class="label">Expected</div><pre>${escapeHtml(show(c.expected))}</pre>`;
  if (c.stdout) html += `<div class="label">Stdout</div><pre>${escapeHtml(c.stdout)}</pre>`;
  html += `<div class="label">Time: ${formatMs(c.time_ms)}</div>`;
  $("case-detail").innerHTML = html;
}

// ---- helpers ----
function show(v) {
  const s = JSON.stringify(v);
  return s.length > MAX_SHOW ? s.slice(0, MAX_SHOW) + ` … (${s.length} chars)` : s;
}
function formatMs(ms) {
  if (ms < 0.1) return "under 0.1 ms"; // browsers limit timer precision
  return ms < 1 ? `${(ms * 1000).toFixed(0)} µs` : ms < 1000 ? `${ms.toFixed(2)} ms` : `${(ms / 1000).toFixed(2)} s`;
}
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch]);
}
