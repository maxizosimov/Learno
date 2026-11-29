const $ = (id) => document.getElementById(id);
const MAX_SHOW = 300; // truncate huge inputs/outputs in the results panel

let editor;
let current; // the loaded problem

// ---- drafts: your code is saved per problem in the browser ----
const draftKey = (slug) => `learno:draft:${slug}`;
function loadDraft(slug) {
  try { return localStorage.getItem(draftKey(slug)); } catch { return null; }
}
function saveDraft(slug, code) {
  try { localStorage.setItem(draftKey(slug), code); } catch {}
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
  const problems = await (await fetch("/api/problems")).json();
  const select = $("problem-select");
  select.innerHTML = problems
    .map((p) => `<option value="${p.slug}">${escapeHtml(p.title)} (${p.difficulty})</option>`)
    .join("");
  const fromHash = location.hash.slice(1);
  if (problems.some((p) => p.slug === fromHash)) select.value = fromHash;
  select.onchange = () => loadProblem(select.value);
  if (problems.length) loadProblem(select.value);
}

async function loadProblem(slug) {
  current = await (await fetch(`/api/problems/${slug}`)).json();
  location.hash = slug;
  $("title").textContent = current.title;
  $("meta").innerHTML =
    `<span class="tag ${current.difficulty}">${current.difficulty}</span>` +
    current.tags.map((t) => `<span class="tag">${escapeHtml(t)}</span>`).join("");
  $("description").innerHTML = marked.parse(current.description);
  editor.setValue(loadDraft(slug) ?? current.starter_code);
  clearResults();
}

$("reset-btn").onclick = () => {
  if (current && confirm("Replace your code with the starter code?")) editor.setValue(current.starter_code);
};
$("run-btn").onclick = () => execute("run");
$("submit-btn").onclick = () => execute("submit");

// ---- run / submit ----
async function execute(kind) {
  if (!current) return;
  setBusy(true);
  $("status").textContent = kind === "run" ? "Running…" : "Submitting…";
  $("status").className = "";
  try {
    const res = await fetch(`/api/problems/${current.slug}/${kind}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code: editor.getValue() }),
    });
    showResults(await res.json(), kind);
  } catch (err) {
    $("status").textContent = "Couldn't reach the server";
    $("status").className = "bad";
  } finally {
    setBusy(false);
  }
}

function setBusy(busy) {
  ["run-btn", "submit-btn"].forEach((id) => ($(id).disabled = busy));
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
  return ms < 1 ? `${(ms * 1000).toFixed(0)} µs` : ms < 1000 ? `${ms.toFixed(2)} ms` : `${(ms / 1000).toFixed(2)} s`;
}
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch]);
}
