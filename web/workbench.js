// The workspace: one question or exercise, the editor, its tests, the timer and the record of the attempt.
import { linkTo, loadItem } from "./catalog.js";
import { initCoach, openCoach, resetCoach } from "./coach.js";
import { ERRORS_GUIDE, guideFor, MISTAKE_SECTIONS, showGuide } from "./guides.js";
import { escapeHtml, formatClock, getSetting } from "./html.js";
import { renderMarkdown } from "./markdown.js";
import { runExercise, runSolution, warmUp } from "./runner.js";
import { classifyMistake, targetMinutes, whyNotClean } from "./skills.js";

const $ = (id) => document.getElementById(id);
const MAX_SHOW = 300; // truncate huge inputs/outputs in the results panel
const RESUME_WITHIN = 12 * 60 * 60 * 1000; // coming back later than this starts a new attempt
const PASS_REVIEW = 0.7; // share of the design checklist that counts as solved
const MIN_ANSWER = 200; // characters to write before the design checklist opens
const MONACO = "https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.45.0/min";

let app; // { record, latest, next }
let editor; // promise of the Monaco editor
let current; // the open item, with its content
let models = new Map(); // file name -> Monaco model
let attempt;
let lastRun; // { code, result }
let busy = false;
let opens = 0; // ignores a slow load if you've opened something else since

const isDesign = () => current?.topic === "System design";
const interview = () => Boolean(getSetting("interview"));
const finished = () => attempt.solved || attempt.gaveUp;

// ---- drafts: your code is saved per item in the browser ----
const draftKey = (slug) => `learno:draft:${slug}`;
const stash = (key) => ({
  get: () => { try { return localStorage.getItem(key); } catch { return null; } },
  set: (value) => { try { localStorage.setItem(key, value); } catch {} },
  remove: () => { try { localStorage.removeItem(key); } catch {} },
});
const draft = (slug) => stash(draftKey(slug));
const oldCode = (slug) => stash(`learno:last:${slug}`);

// Exercises have several files, so their drafts are JSON. Questions are plain code.
const starterFiles = (item) => (item.kind === "exercise" ? item.files : { "solution.py": item.starterCode });
const pack = (files) => (current.kind === "exercise" ? JSON.stringify(files) : files["solution.py"]);
function unpack(item, text) {
  const starter = starterFiles(item);
  if (text === null) return starter;
  if (item.kind !== "exercise") return { "solution.py": text };
  try {
    const saved = JSON.parse(text);
    return Object.fromEntries(Object.keys(starter).map((name) => [name, saved[name] ?? starter[name]]));
  } catch {
    return starter;
  }
}
const readFiles = () => Object.fromEntries([...models].map(([name, model]) => [name, model.getValue()]));

// ---- editor ----
function createEditor() {
  require.config({ paths: { vs: `${MONACO}/vs` } });
  // Monaco's web workers can't load cross-origin directly; proxy them through a data: URL.
  window.MonacoEnvironment = {
    getWorkerUrl: () =>
      "data:text/javascript;charset=utf-8," +
      encodeURIComponent(`self.MonacoEnvironment={baseUrl:"${MONACO}/"};importScripts("${MONACO}/vs/base/worker/workerMain.js");`),
  };
  return new Promise((resolve, reject) => {
    require(["vs/editor/editor.main"], () => {
      const dark = matchMedia("(prefers-color-scheme: dark)");
      const theme = () => (dark.matches ? "vs-dark" : "vs");
      const made = monaco.editor.create($("editor"), {
        model: null,
        theme: theme(),
        fontSize: 15,
        fontFamily: getComputedStyle(document.documentElement).getPropertyValue("--mono"),
        minimap: { enabled: false },
        automaticLayout: true,
        tabSize: 4,
        scrollBeyondLastLine: false,
      });
      dark.addEventListener("change", () => monaco.editor.setTheme(theme()));
      document.fonts?.ready.then(() => monaco.editor.remeasureFonts());
      made.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => execute("run"));
      made.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter, () => execute("submit"));
      resolve(made);
    }, reject);
  });
}

async function showFiles(files) {
  const made = await editor;
  made.setModel(null);
  models.forEach((m) => m.dispose());
  models = new Map(
    Object.entries(files).map(([name, text]) => {
      const model = monaco.editor.createModel(text, name.endsWith(".md") ? "markdown" : "python");
      model.onDidChangeContent(() => draft(current.slug).set(pack(readFiles())));
      return [name, model];
    })
  );
  const names = [...models.keys()];
  $("file-tabs").hidden = names.length < 2;
  $("file-tabs").replaceChildren(
    ...names.map((name) => {
      const tab = document.createElement("button");
      tab.textContent = name;
      tab.setAttribute("role", "tab");
      tab.onclick = () => selectFile(name);
      return tab;
    })
  );
  await selectFile(names[0]);
}

async function selectFile(name) {
  (await editor).setModel(models.get(name));
  for (const tab of $("file-tabs").children) tab.setAttribute("aria-selected", tab.textContent === name);
}

// ---- opening and leaving ----
export function initWorkbench(hooks) {
  app = hooks;
  initCoach(coachContext, () => {
    if (finished()) return;
    attempt.coach += 1;
    save();
  });
  $("problem-tab").onclick = () => showTab("problem");
  $("reading-tab").onclick = () => openReading();
  $("coach-tab").onclick = () => showTab("coach");
  $("run-btn").onclick = () => execute("run");
  $("submit-btn").onclick = () => execute("submit");
  $("reset-btn").onclick = () => {
    if (current && confirm("Replace your code with the starting code?")) showFiles(starterFiles(current)).then(() => draft(current.slug).remove());
  };
  $("restore-btn").onclick = async () => {
    const text = oldCode(current.slug).get();
    if (text === null || !confirm("Replace your code with what you had last time?")) return;
    await showFiles(unpack(current, text));
    draft(current.slug).set(text);
  };
  $("giveup-btn").onclick = moveOn;
  setInterval(tick, 1000);
  // Closing the tab shouldn't lose the time spent.
  document.addEventListener("visibilitychange", () => document.hidden && leave());
}

/** Show an item from the catalog. */
export async function openWork(item) {
  const id = ++opens;
  clearResults();
  $("title").textContent = item.title;
  $("meta").innerHTML = $("asked-at").innerHTML = $("description").innerHTML = "";
  $("status").textContent = "Loading…";
  updateButtons();
  warmUp().then(() => ($("python-status").textContent = ""), () => ($("python-status").textContent = "Python didn't load. Press Run to try again."));
  let loaded;
  try {
    editor ??= createEditor();
    [loaded] = await Promise.all([loadItem(item), editor]);
  } catch (err) {
    if (id === opens) showFailure("Couldn't open this one. Check your internet connection, then reload.", err);
    return;
  }
  if (id !== opens) return;

  current = loaded;
  const last = app.latest(item.slug);
  const resume = last && !last.solved && !last.gaveUp && Date.now() - last.at < RESUME_WITHIN;
  attempt = resume ? { ...last } : newAttempt(item);
  if (last && !resume && draft(item.slug).get() !== null) {
    // A fresh go at something you've done before: start clean, but keep the old code within reach.
    oldCode(item.slug).set(draft(item.slug).get());
    draft(item.slug).remove();
  }
  lastRun = undefined;
  $("restore-btn").hidden = oldCode(item.slug).get() === null;
  $("run-btn").hidden = isDesign();
  $("submit-btn").textContent = isDesign() ? "Compare" : "Submit";
  showBrief();
  await showFiles(unpack(current, draft(item.slug).get()));
  if (id !== opens) return;
  clearResults();
  resetCoach();
  $("coach-tab").disabled = $("reading-tab").disabled = interview();
  showTab("problem");
  tick();
  updateButtons();
}

function newAttempt({ slug, title, kind, topic, difficulty, tags, minutes }) {
  const id = crypto.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(36).slice(2)}`;
  return {
    id, slug, title, kind, topic, difficulty, tags, ...(minutes && { minutes }), interview: interview(),
    at: Date.now(), seconds: 0, tries: 0, coach: 0, solved: false, mistakes: {},
  };
}

function showBrief() {
  const intro = current.kind === "bug" ? "**This solution has one bug.** Find it and fix it, without rewriting the rest.\n\n" : "";
  $("title").textContent = current.kind === "bug" ? `Bug hunt: ${current.title}` : current.title;
  // Topics and tags would give the approach away, so they stay hidden until it's solved.
  $("meta").innerHTML =
    `<span class="tag ${current.difficulty}">${current.difficulty}</span>` +
    (current.difficulty === "Basic" ? `<span class="tag">${escapeHtml(current.topic)}</span>` : `<span class="tag">Aim for ${targetMinutes(current)} minutes</span>`) +
    (current.style ? `<span class="tag">${escapeHtml(current.style)} style</span>` : "") +
    (finished() ? current.tags.map((t) => `<span class="tag">${escapeHtml(t)}</span>`).join("") : "");
  const names = (current.companies ?? []).map((c) => c.name);
  $("asked-at").textContent = names.length ? `Reported at ${names.slice(0, 6).join(", ")}${names.length > 6 ? ` and ${names.length - 6} more` : ""}` : "";
  $("description").innerHTML = renderMarkdown(intro + (current.description ?? current.brief));
  $("problem-panel").scrollTop = 0;
}

/** Called before going to another page. */
export async function closeWork() {
  opens++;
  leave();
  current = undefined;
  resetCoach();
}

// Time only matters once something was tried.
function leave() {
  if (current && !finished() && (attempt.tries || attempt.coach || Object.keys(attempt.mistakes).length)) save();
}

async function save() {
  attempt = { ...attempt, at: Date.now(), code: draft(current.slug).get()?.slice(0, 20_000) ?? "" };
  const stored = await app.record(attempt);
  if (!stored) $("summary").textContent += " Your progress couldn't be saved.";
}

async function moveOn() {
  if (!current || !attempt) return;
  if (!finished()) {
    attempt.gaveUp = true;
    await save();
  }
  location.hash = "#/";
}

// ---- timer ----
function tick() {
  if (!current || !attempt) return ($("timer").textContent = "");
  if (!document.hidden && !finished()) attempt.seconds += 1;
  const limit = targetMinutes(current) * 60;
  const over = attempt.seconds > limit;
  $("timer").textContent = attempt.interview && !over ? formatClock(limit - attempt.seconds) : formatClock(attempt.seconds);
  $("timer").classList.toggle("over", over);
}

// ---- side panel ----
function showTab(name) {
  for (const tab of ["problem", "reading", "coach"]) {
    $(`${tab}-panel`).hidden = tab !== name;
    $(`${tab}-tab`).classList.toggle("active", tab === name);
    $(`${tab}-tab`).setAttribute("aria-pressed", tab === name);
  }
  if (name === "coach") openCoach();
}

/** The topic's reading, or the part of the errors reading about one kind of mistake. */
function openReading(mistake) {
  showTab("reading");
  const panel = $("reading-panel");
  const item = current;
  if (!item) return;
  const show = async (name, section) => {
    panel.innerHTML = "<p>Loading…</p>";
    panel.scrollTop = 0;
    await showGuide(panel, name, section, () => item === current);
  };
  if (mistake) return show(ERRORS_GUIDE, MISTAKE_SECTIONS[mistake]);
  if (item.kind !== "question" || item.difficulty === "Basic" || finished()) return show(guideFor(item.topic));
  // In an interview, seeing which technique fits is half the work.
  panel.innerHTML = `<h1>Try it first</h1><p>The reading explains the technique behind this question, so its title is already a hint. It isn't about this question, and opening it doesn't count against a clean solve.</p><button class="primary">Show the reading</button>`;
  panel.querySelector("button").onclick = () => show(guideFor(item.topic));
}

/** What the coach may know: your code, the last error, and names it must not see or write code with. */
function coachContext() {
  const files = readFiles();
  const code = current.kind === "exercise" ? Object.entries(files).map(([n, t]) => `# ${n}\n${t}`).join("\n\n") : files["solution.py"];
  const failed = lastRun?.result.cases.find((c) => c.error);
  const error = lastRun && (lastRun.result.message ?? failed?.error);
  const names = [...code.matchAll(/\bdef\s+(\w+)/g)].map((m) => m[1]);
  if (current.testsText) names.push(...Object.keys(JSON.parse(current.testsText)[0].input));
  const { method, function: name, class: design } = current.metaText ? JSON.parse(current.metaText) : {};
  return { code, error, secret: method ?? name ?? design, beginner: current.difficulty === "Basic", names: names.filter((n) => n.length > 1 && !n.startsWith("__")) };
}

// ---- run / submit ----
async function execute(kind) {
  if (!current || busy || $("submit-btn").disabled) return;
  if (isDesign()) return kind === "submit" && showChecklist();
  const item = current;
  const files = readFiles();
  busy = true;
  updateButtons();
  clearResults();
  $("status").textContent = kind === "run" ? "Running…" : "Submitting…";
  try {
    const all = kind === "submit";
    const result = item.kind === "exercise" ? await runExercise(files, item.tests, all) : await runSolution(files["solution.py"], item, all);
    $("python-status").textContent = "";
    if (item !== current) return;
    lastRun = { result };
    showResults(result, kind);
    offerHelp(classifyMistake(result));
    await score(result, kind);
  } catch (err) {
    if (item === current) showFailure("Couldn't load Python. Check your internet connection.", err);
  } finally {
    busy = false;
    updateButtons();
  }
}

function offerHelp(mistake) {
  if (!mistake || attempt.interview) return;
  $("about-mistake").hidden = false;
  $("about-mistake").onclick = () => openReading(mistake);
}

async function score(result, kind) {
  if (finished()) return;
  const mistake = classifyMistake(result);
  if (mistake) {
    // Running the starting code isn't a mistake.
    if (draft(current.slug).get() === null) return;
    attempt.mistakes = { ...attempt.mistakes, [mistake]: (attempt.mistakes[mistake] ?? 0) + 1 };
    if (kind === "submit") attempt.tries += 1;
    return save();
  }
  if (kind === "submit") await finish();
}

async function finish() {
  attempt.solved = true;
  await save();
  const reason = whyNotClean(attempt);
  const next = app.next(current);
  $("outcome").innerHTML =
    `<p>${reason ? `Solved, but not a clean solve: ${escapeHtml(reason)}. It comes back in three days.` : `Clean solve in ${formatClock(attempt.seconds)}.`}</p>` +
    (next ? `<a class="button" href="${linkTo(next.item)}">Next: ${escapeHtml(next.item.title)}</a> ` : "") +
    `<a class="button quiet" href="#/">Home</a>` +
    (reason ? ` <button id="read-topic">Read about ${escapeHtml(current.topic)}</button>` : "");
  if (reason) $("read-topic").onclick = () => openReading();
  $("reading-tab").disabled = false;
  $("outcome").hidden = false;
  $("results").scrollTop = 0;
  showBrief();
}

function updateButtons() {
  for (const id of ["run-btn", "submit-btn"]) $(id).disabled = busy || !current;
}

// ---- system design ----
function showChecklist() {
  clearResults();
  // The list gives the answer away, so it only opens once there's something to compare.
  const written = readFiles()["answer.md"].length - current.files["answer.md"].length;
  if (written < MIN_ANSWER && !finished()) {
    $("status").textContent = "Write your answer first, then compare it.";
    return;
  }
  $("status").textContent = "Compare your answer";
  $("case-detail").innerHTML =
    `<p>Tick what your answer really covers. Interviewers look for these.</p>
     <ul class="checklist">${current.checklist.map((text) => `<li><label><input type="checkbox"> <span>${escapeHtml(text)}</span></label></li>`).join("")}</ul>
     <button id="save-review" class="primary">Save review</button>`;
  $("save-review").onclick = async () => {
    if (finished()) return;
    const boxes = [...$("case-detail").querySelectorAll("input")];
    const ticked = boxes.filter((b) => b.checked).length;
    attempt.score = [ticked, boxes.length];
    $("save-review").disabled = true;
    $("summary").textContent = `${ticked} of ${boxes.length} covered`;
    if (ticked / boxes.length >= PASS_REVIEW) return finish();
    attempt.tries += 1;
    attempt.gaveUp = true; // you've seen the list now; try again another day
    await save();
    $("outcome").innerHTML = `<p>Cover at least ${Math.ceil(PASS_REVIEW * boxes.length)} to pass. This one comes back in three days.</p><a class="button" href="#/">Home</a>`;
    $("outcome").hidden = false;
    $("results").scrollTop = 0;
  };
}

// ---- results ----
function showFailure(text, err) {
  clearResults();
  $("status").textContent = text;
  $("status").className = "bad";
  $("case-detail").innerHTML = `<pre class="error">${escapeHtml(err.message)}</pre>`;
}

function clearResults() {
  $("status").textContent = isDesign() ? "Write your answer, then compare it with what interviewers look for." : "Run your code to see results.";
  $("status").className = "";
  $("summary").textContent = "";
  $("outcome").hidden = $("about-mistake").hidden = true;
  for (const id of ["outcome", "case-tabs", "case-detail"]) $(id).innerHTML = "";
}

function showResults(r, kind) {
  clearResults();
  $("status").textContent = r.status;
  $("status").className = r.status === "Accepted" ? "ok" : "bad";
  if (r.message) {
    $("case-detail").innerHTML = `<pre class="error">${escapeHtml(r.message)}</pre>`;
    return;
  }
  const parts = [`${r.passed} of ${r.total} tests passed`];
  if (r.runtime_ms != null && r.status === "Accepted") parts.push(`in ${formatMs(r.runtime_ms)}`);
  $("summary").textContent = parts.join(" ");
  if (current.kind === "exercise") return showTestList(r.cases);

  // On submit, like LeetCode: show only the first failing case (or nothing extra if all pass).
  let cases = r.cases.map((c, i) => ({ ...c, n: i + 1 }));
  if (kind === "submit") {
    const firstFail = cases.find((c) => !c.passed);
    if (firstFail?.hidden && attempt.interview) {
      $("case-detail").innerHTML = "<p>A hidden test failed. Under interview conditions you don't see which.</p>";
      return;
    }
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

function showTestList(cases) {
  const items = cases.map((c) => {
    const secret = c.hidden && !c.passed && attempt.interview;
    const detail = secret ? "" : (c.error ? `<pre class="error">${escapeHtml(c.error)}</pre>` : "") + (c.stdout ? `<div class="label">Printed</div><pre>${escapeHtml(c.stdout)}</pre>` : "");
    return `<li><span class="${c.passed ? "pass" : "fail"}">${escapeHtml(secret ? "A hidden test failed" : c.title)}</span>${detail}</li>`;
  });
  $("case-detail").innerHTML = `<ul class="tests">${items.join("")}</ul>`;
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
  if (c.stdout) html += `<div class="label">Printed</div><pre>${escapeHtml(c.stdout)}</pre>`;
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
