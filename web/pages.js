// The pages around the workspace: home, progress, the question library and the real-world exercises.
import { CATEGORIES, GROUPS, linkTo, REAL_TOPICS, STAGES } from "./catalog.js";
import { describePattern } from "./coach.js";
import { ERRORS_GUIDE, mistakeLink, MISTAKE_SECTIONS, readLink, showGuide, topicsOf } from "./guides.js";
import { escapeHtml, formatClock, getSetting, setSetting } from "./html.js";
import { renderMarkdown } from "./markdown.js";
import { buildPath, markOf } from "./path.js";
import {
  ALL_LEVELS, basicsProgress, CHECKPOINT, commonMistakes, isClean, latestAttempts, learningPath, LEVELS, MISTAKES, NEEDED, recommend,
  skillMap, whyNotClean, WINDOW,
} from "./skills.js";

const PAGE_SIZE = 60;
const $ = (id) => document.getElementById(id);
const page = $("page");
const BUG_TOPIC = "Bug hunts";
export const realTopics = (catalog) => (catalog.bugs.length ? [BUG_TOPIC, ...REAL_TOPICS] : REAL_TOPICS);

const plural = (n, word) => `${n.toLocaleString("en")} ${word}${n === 1 ? "" : "s"}`;
const option = (value, label, selected) => `<option value="${escapeHtml(value)}"${value === selected ? " selected" : ""}>${escapeHtml(label)}</option>`;

// ---- what you're preparing for ----
/** The questions for the chosen company or group, most reported first. */
export function focusOn(questions, focus) {
  if (!focus) return questions;
  const [kind, name] = [focus.slice(0, focus.indexOf(":")), focus.slice(focus.indexOf(":") + 1)];
  const hit = (c) => (kind === "company" ? c.name === name : c.segment === name);
  return questions
    .map((q) => {
      const listed = q.companies.filter(hit);
      const recent = listed.filter((c) => q.recent.has(c.name)).length;
      return { ...q, listed: listed.length, popularity: kind === "company" ? q.popularity + 100 * recent : listed.length };
    })
    .filter((q) => q.listed);
}

function focusOptions(companies, selected) {
  return (
    option("", "All companies", selected) +
    `<optgroup label="Groups">${GROUPS.map((g) => option(`group:${g}`, g, selected)).join("")}</optgroup>` +
    `<optgroup label="Companies">${companies.map((c) => option(`company:${c.name}`, c.name, selected)).join("")}</optgroup>`
  );
}

/** The basics are for everyone; after that, only what the chosen company asks. */
const pathItems = ({ questions }) => {
  const basic = (q) => q.difficulty === "Basic";
  return [...questions.filter(basic), ...focusOn(questions.filter((q) => !basic(q)), getSetting("focus"))];
};

export function nextUp(catalog, attempts, real = false, count = 4) {
  if (real) return recommend([...catalog.bugs, ...catalog.exercises], attempts, [{ topics: realTopics(catalog) }], Date.now(), count);
  const picks = recommend(pathItems(catalog), attempts, STAGES, Date.now(), count);
  return picks.length ? picks : recommend(catalog.questions, attempts, STAGES, Date.now(), count);
}

/** What to offer after solving an item: the topic's next step in the basics, otherwise the best pick. */
export function nextAfter(catalog, attempts, item) {
  if (item.difficulty === "Basic") {
    const { steps, done } = basicsProgress(catalog.questions, attempts, item.topic);
    const at = steps.findIndex((s) => s.item.slug === item.slug);
    const open = [...steps.slice(at + 1), ...steps.slice(0, at)].find((s) => !s.attempt?.solved);
    if (open && !done) return { item: open.item };
  }
  return nextUp(catalog, attempts, item.kind !== "question", 1)[0];
}

// ---- marks ----
const MARK_TEXT = { "": "Not tried", clean: "Clean solve", helped: "Solved, not clean", missed: "Not solved" };
const slot = (a) => {
  const mark = markOf(a);
  const text = a ? `${a.title}: ${MARK_TEXT[mark]}` : MARK_TEXT[mark];
  return `<span class="slot ${mark}" role="img" aria-label="${escapeHtml(text)}" title="${escapeHtml(text)}"></span>`;
};

function skillTable(items, attempts, topics, current, link) {
  const skills = new Map(skillMap(attempts, topics).map((s) => [s.topic, s]));
  const levels = topics.some((t) => !isBasicTopic(items, t));
  const body = topics.map((topic) => {
    const s = skills.get(topic);
    const basics = isBasicTopic(items, topic) && basicsProgress(items, attempts, topic);
    const cells = basics
      ? `<td colspan="3"><span class="slots basics${basics.done ? " cleared" : ""}">${basics.steps.map(({ item, attempt }, i) =>
          `${i === basics.steps.length - CHECKPOINT ? `<span class="gate" title="Checkpoint: solve these ${CHECKPOINT} cleanly to finish the topic"></span>` : ""}<a href="${linkTo(item)}" title="${escapeHtml(item.title)}" aria-label="${escapeHtml(`${item.title}: ${MARK_TEXT[markOf(attempt)]}`)}"><span class="slot ${markOf(attempt)}"></span></a>`).join("")}</span></td>`
      : s.levels.map((l) => {
          const slots = Array.from({ length: WINDOW }, (_, i) => slot(l.marks[i])).join("");
          return `<td><span class="slots${l.cleared ? " cleared" : ""}">${slots}</span></td>`;
        }).join("");
    const now = (basics || s).done ? "Done" : topic === current ? "You're here" : basics ? (basics.clean ? `${basics.clean} of ${basics.steps.length}` : "") : s.seen ? `On ${s.current}` : "";
    return `<tr class="${topic === current ? "now" : ""}"><th scope="row"><a href="${link(topic)}">${escapeHtml(topic)}</a> <a class="read" href="${readLink(topic)}" aria-label="Read about ${escapeHtml(topic)}">Read</a></th>${cells}<td class="wide">${now}</td></tr>`;
  });
  const heads = levels ? LEVELS.map((l) => `<th scope="col">${l}</th>`).join("") : `<th scope="col" colspan="3">Steps, easiest first</th>`;
  return `<table class="map"><thead><tr><th scope="col">Topic</th>${heads}<th scope="col" class="wide">Now</th></tr></thead><tbody>${body.join("")}</tbody></table>`;
}

const isBasicTopic = (items, topic) => items.some((i) => i.topic === topic && i.difficulty === "Basic");

/** For each stage: how many topics are done, and whether that's all of them. */
function stageProgress(items, attempts) {
  const done = new Map(skillMap(attempts, CATEGORIES).map((s) => [s.topic, s.done]));
  return STAGES.map((stage) => {
    const n = stage.topics.filter((t) => (isBasicTopic(items, t) ? basicsProgress(items, attempts, t).done : done.get(t))).length;
    return { ...stage, n, done: n === stage.topics.length };
  });
}

/** The last two in this topic weren't clean. */
const stuckOn = (attempts, topic) => {
  const last = latestAttempts(attempts).filter((a) => a.topic === topic).slice(-2);
  return last.length === 2 && !last.some(isClean);
};

// ---- home ----
const ICONS = {
  start: '<path d="M8 5.5v13l11-6.5z" fill="currentColor"/>',
  clean: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  missed: '<path d="M18.5 12a6.5 6.5 0 1 1-2-4.7M17 3.5v4h-4"/>',
  checkpoint: '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z" fill="currentColor"/>',
  read: '<path d="M12 6.5C10 5 7 4.5 4 5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5V5c-3-.5-6 0-8 1.5zm0 0v13"/>',
};
const icon = (name) => `<svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[name === "helped" ? "clean" : name]}</svg>`;
const STEP_TEXT = { "": "", clean: ", solved", helped: ", solved with help", missed: ", not solved yet" };

/** One round button. The path swings left and right, a little further at each step. */
function stepNode({ item, mark, checkpoint, start }, i, jump) {
  const face = start ? icon("start") : mark ? icon(mark) : checkpoint ? icon("checkpoint") : i + 1;
  const title = escapeHtml(item.title);
  const swing = [0, 1, 1.6, 1, 0, -1, -1.6, -1][i % 8];
  return `<li style="--swing:${swing}"><a class="node ${start ? "start" : mark}" href="${linkTo(item)}" title="${title}"${start ? "" : ` aria-label="${title}${STEP_TEXT[mark]}"`}>
    ${start ? `<span class="bubble"><b>${mark ? "Try again" : "Start"}</b>${title}</span>` : ""}<span class="face">${face}</span></a>
    ${jump ? `<a class="jump${swing > 0 ? " left" : ""}" href="${linkTo(item)}">Too easy? Jump here</a>` : ""}</li>`;
}

function unitCard(unit, attempts) {
  const level = unit.level === "Basic" ? "" : ` <span class="level">${unit.level}</span>`;
  const gate = unit.steps.findIndex((s) => s.checkpoint);
  // Offer the shortcut only while the start is still before the checkpoint.
  const jumpAt = unit.current && gate > unit.steps.findIndex((s) => s.start) ? gate : -1;
  const count = unit.done ? "Done" : `${unit.clean} / ${unit.total}`;
  return `<li><details class="unit${unit.current ? " current" : ""}${unit.done ? " done" : ""}"${unit.current ? " open" : ""}>
    <summary><span class="name">${escapeHtml(unit.topic)}${level}</span><span class="count">${count}</span>
      <span class="meter"><span style="width:${unit.done ? 100 : (100 * unit.clean) / unit.total}%"></span></span></summary>
    ${unit.current && stuckOn(attempts, unit.topic) ? `<p class="hint">This one's tricky. Read a little first, it helps more than another try.</p>` : ""}
    <a class="read-unit" href="${readLink(unit.topic)}" aria-label="Read about ${escapeHtml(unit.topic)}">${icon("read")}Quick read</a>
    <ol class="steps">${unit.steps.map((s, i) => stepNode(s, i, i === jumpAt)).join("")}</ol></details></li>`;
}

export function showHome(catalog, attempts) {
  const [first] = nextUp(catalog, attempts, false, 1);
  const stages = buildPath(pathItems(catalog), attempts, STAGES, first);
  const here = stages.findIndex((s) => s.units.some((u) => u.current));
  // The basics are the same for everyone, so the company only matters after them.
  const focus = catalog.companies.length && (stages[0].done || getSetting("focus"));
  const lost = first && here < 0;

  page.innerHTML = `<div class="page home"><h1 class="visually-hidden">Your path</h1>
    ${focus ? `<div class="toolbar"><label>Preparing for <select id="focus">${focusOptions(catalog.companies, getSetting("focus"))}</select></label></div>` : ""}
    ${first ? "" : `<p class="finish">You've tried everything here. <a href="#/practice">Pick any question to do again</a></p>`}
    ${lost ? `<ol class="steps">${stepNode({ item: first.item, mark: "", start: true }, 0)}</ol>` : ""}
    <ol class="path">${stages.map((s, i) => `<li><details class="stage"${i === Math.max(0, here) ? " open" : ""}>
      <summary><h2>${s.name}</h2><span class="count">${s.done ? "Done" : `${s.units.filter((u) => u.done).length} / ${s.units.length}`}</span></summary>
      <ol class="units">${s.units.map((u) => unitCard(u, attempts)).join("")}</ol></details></li>`).join("")}</ol></div>`;

  if ($("focus")) {
    $("focus").onchange = () => {
      setSetting("focus", $("focus").value);
      showHome(catalog, attempts);
      $("focus")?.focus();
    };
  }
  // Further along the path, the start would be below the edge of the screen.
  const start = page.querySelector(".node.start");
  if (start && start.getBoundingClientRect().bottom > innerHeight - 40) start.scrollIntoView({ block: "center" });
}

// ---- progress ----
export function showProgress(catalog, attempts) {
  const here = learningPath(pathItems(catalog), attempts, STAGES).find((p) => !p.cleared && p.items.length)?.topic;
  const stages = stageProgress(catalog.questions, attempts);
  const now = Math.max(0, stages.findIndex((s) => s.topics.includes(here)));
  const mistakes = commonMistakes(attempts).slice(0, 5);
  const most = mistakes[0]?.[1] ?? 1;
  const recent = latestAttempts(attempts).slice(-8).reverse();
  const table = (topics, items, current, view) => skillTable(items, attempts, topics, current, (t) => `#/${view}?topic=${encodeURIComponent(t)}`);

  page.innerHTML = `<div class="page"><h1>Progress</h1>
    <h2>What trips you up</h2>
    ${mistakes.length ? `<ul class="mistakes">${mistakes.map(([kind, n]) => `<li><a href="${mistakeLink(kind)}">${MISTAKES[kind] ?? escapeHtml(kind)}</a><span class="bar" style="width:${(100 * n) / most}%"></span><span class="count">${n}</span></li>`).join("")}</ul>
      <button id="explain">Explain my pattern</button> <span id="explain-status" role="status"></span><div id="pattern" class="markdown"></div>`
    : `<p class="lead">Nothing yet. Solve a few questions and your common mistakes show up here.</p>`}

    ${recent.length ? `<h2>Recent work</h2>${rows(recent.map((a) => ({ item: { ...a, companies: [] }, attempt: a })), true)}` : ""}

    <h2>All topics</h2>
    <p class="legend">${Object.entries(MARK_TEXT).reverse().map(([m, text]) => `<span><span class="slot ${m}"></span>${text}</span>`).join("")}</p>
    <ol class="topics">${stages.map((s, i) => `<li><details${i === now ? " open" : ""}>
      <summary><span class="stage-name">${s.name}</span> <span class="count">${s.done ? "Done" : `${s.n} / ${s.topics.length}`}</span></summary>
      ${table(s.topics, catalog.questions, here, "practice")}</details></li>`).join("")}
      <li><details><summary><span class="stage-name">Real world</span></summary>${table(realTopics(catalog), [], null, "real")}</details></li></ol>
    <details class="rules"><summary>How do I finish a topic?</summary>
      <p>A clean solve is on time, without the coach, with at most two failed submits. In the basics, solve the last ${CHECKPOINT} steps cleanly. After that, ${NEEDED} clean solves out of your last ${WINDOW} clear a level, and clearing Medium finishes the topic.</p></details>
  </div>`;
  if ($("explain")) $("explain").onclick = () => explain(catalog, attempts);
}

/** The practice record in words, for the local model. */
function recordText(catalog, attempts) {
  const line = (s) => `${s.topic}: ${s.levels.filter((l) => l.marks.length).map((l) => `${l.clean} of ${l.marks.length} ${l.level} clean`).join(", ")}`;
  const basics = CATEGORIES.filter((t) => isBasicTopic(catalog.questions, t)).map((t) => basicsProgress(catalog.questions, attempts, t));
  const started = basics.map((b) => [b, b.steps.filter((s) => s.attempt).length]).filter(([, n]) => n);
  const seen = skillMap(attempts, [...CATEGORIES, ...realTopics(catalog)]).filter((s) => s.seen).map(line);
  const recent = latestAttempts(attempts).slice(-10).map((a) => {
    const how = !a.solved ? "not solved" : (whyNotClean(a) ?? "clean");
    return `${a.title} (${a.difficulty}, ${a.topic}): ${how}, ${a.tries} failed submits, ${Math.round(a.seconds / 60)} minutes`;
  });
  const mistakes = commonMistakes(attempts).map(([k, n]) => `${MISTAKES[k]}: ${n}`);
  seen.unshift(...started.map(([b, n]) => `${b.topic} (Python basics): ${b.clean} of ${n} clean`));
  return `Topics\n${seen.join("\n")}\n\nMistakes\n${mistakes.join("\n")}\n\nLatest questions\n${recent.join("\n")}`;
}

async function explain(catalog, attempts) {
  const [button, status, out] = ["explain", "explain-status", "pattern"].map($);
  button.disabled = true;
  status.textContent = "Asking your local model… The first time can take a minute.";
  try {
    out.innerHTML = renderMarkdown(await describePattern(recordText(catalog, attempts)));
    status.textContent = "";
  } catch (err) {
    status.textContent = err.message;
  }
  button.disabled = false;
}

// ---- lists ----
function rows(entries, recent = false, heading = "Reported at", groupOf = null) {
  let group;
  const body = entries.map(({ item, attempt }) => {
    const names = item.companies.slice(0, 3).map((c) => c.name).join(", ");
    const more = item.companies.length > 3 ? ` and ${item.companies.length - 3} more` : "";
    const last = recent
      ? `${attempt.solved ? `Solved in ${formatClock(attempt.seconds)}` : "Not solved"}`
      : escapeHtml(item.kind === "exercise" ? item.style : names + more);
    const title = groupOf?.(item);
    const divider = title && title !== group ? `<tr class="group"><th colspan="4" scope="colgroup">${escapeHtml(title)} <a class="read" href="${readLink(item.topic)}" aria-label="Read about ${escapeHtml(item.topic)}">Read</a></th></tr>` : "";
    group = title;
    return `${divider}<tr><td>${slot(attempt)}</td><td><a href="${linkTo(item)}">${escapeHtml(item.title)}</a>${groupOf ? "" : `<small>${escapeHtml(item.topic)}</small>`}</td>
      <td class="${item.difficulty}">${item.difficulty}</td><td class="wide">${last}</td></tr>`;
  });
  return `<table class="rows"><thead><tr><th></th><th>Title</th><th>Level</th><th class="wide">${recent ? "Result" : heading}</th></tr></thead><tbody>${body.join("")}</tbody></table>`;
}

const filters = { practice: { search: "", topic: "", level: "", focus: null, status: "", sort: "" }, real: { search: "", topic: "", level: "", status: "", sort: "" } };
const STATUSES = { todo: "Not tried", redo: "Needs another go", clean: "Clean" };

function library({ kind, title, lead, items, groups, catalog, attempts, topic, suggested }) {
  const chosen = filters[kind];
  if (topic !== null) Object.assign(chosen, { topic, search: "", level: "", status: "" });
  if (chosen.focus === null) chosen.focus = getSetting("focus");
  const latest = new Map(latestAttempts(attempts).map((a) => [a.slug, a]));
  let shown = PAGE_SIZE;
  const topics = groups.flatMap((g) => g.topics);
  const levels = ALL_LEVELS.filter((l) => items.some((i) => i.difficulty === l));
  const rank = new Map(topics.map((t, i) => [t, i]));
  const easiest = (a, b) =>
    levels.indexOf(a.difficulty) - levels.indexOf(b.difficulty) || rank.get(a.topic) - rank.get(b.topic) || Boolean(a.extra) - Boolean(b.extra) || a.order - b.order || a.title.localeCompare(b.title);
  const groupOf = (i) => (i.extra ? `Extra practice: ${i.topic}` : i.difficulty === "Basic" ? `Basics: ${i.topic}` : `${i.difficulty}: ${i.topic}`);

  page.innerHTML = `<div class="page"><h1>${title}</h1><p class="lead">${lead}</p>
    ${suggested ? `<p><a class="button" href="${linkTo(suggested)}">Start: ${escapeHtml(suggested.title)}</a></p>` : ""}
    <div class="toolbar">
      <input id="f-search" type="search" placeholder="Search" aria-label="Search titles and topics" value="${escapeHtml(chosen.search)}">
      <select id="f-topic" aria-label="Topic">${option("", "All topics", chosen.topic)}${groups.map((g) => (g.name ? `<optgroup label="${escapeHtml(g.name)}">` : "") + g.topics.map((t) => option(t, t, chosen.topic)).join("") + (g.name ? "</optgroup>" : "")).join("")}</select>
      <select id="f-level" aria-label="Level">${option("", "All levels", chosen.level)}${levels.map((l) => option(l, l, chosen.level)).join("")}</select>
      ${kind === "practice" && catalog.companies.length ? `<select id="f-focus" aria-label="Company" title="From public lists of what candidates say they were asked">${focusOptions(catalog.companies, chosen.focus)}</select>` : ""}
    </div>
    <details class="more-options"${chosen.status || chosen.sort || getSetting("interview") ? " open" : ""}><summary>More options</summary><div class="toolbar">
      <select id="f-status" aria-label="Progress">${option("", "Any progress", chosen.status)}${Object.entries(STATUSES).map(([v, l]) => option(v, l, chosen.status)).join("")}</select>
      ${kind === "practice" && catalog.companies.length ? `<select id="f-sort" aria-label="Order">${option("", "Easiest first", chosen.sort)}${option("asked", "Most asked first", chosen.sort)}</select>` : ""}
      <label title="A countdown, no coach, and failed hidden tests don't show their input"><input id="interview" type="checkbox"${getSetting("interview") ? " checked" : ""}> Interview conditions</label>
      <button id="f-random">Surprise me</button></div></details>
    <div id="found"></div></div>`;

  let matches = [];
  const draw = () => {
    const words = chosen.search.toLowerCase().split(/\s+/).filter(Boolean);
    matches = (chosen.focus ? focusOn(items, chosen.focus) : [...items]).filter((q) => {
      const text = `${q.title} ${q.topic} ${q.tags.join(" ")}`.toLowerCase();
      const mark = markOf(latest.get(q.slug));
      return (
        words.every((w) => text.includes(w)) &&
        (!chosen.topic || q.topic === chosen.topic) &&
        (!chosen.level || q.difficulty === chosen.level) &&
        (!chosen.status || (chosen.status === "todo" ? !mark : chosen.status === "clean" ? mark === "clean" : mark && mark !== "clean"))
      );
    });
    matches.sort(chosen.sort ? (a, b) => b.popularity - a.popularity || easiest(a, b) : easiest);
    $("f-random").disabled = !matches.length;
    $("found").innerHTML = matches.length
      ? `<p class="lead">${plural(matches.length, kind === "practice" ? "question" : "exercise")}</p>
         ${rows(matches.slice(0, shown).map((item) => ({ item, attempt: latest.get(item.slug) })), false, kind === "practice" ? "Reported at" : "Style or company", chosen.sort ? null : groupOf)}
         ${matches.length > shown ? `<button id="more" class="more">Show ${Math.min(PAGE_SIZE, matches.length - shown)} more</button>` : ""}`
      : `<p class="lead">Nothing matches. Try fewer filters.</p>`;
    if ($("more")) $("more").onclick = () => { shown += PAGE_SIZE; draw(); };
  };
  for (const key of ["search", "topic", "level", "focus", "status", "sort"]) {
    const input = $(`f-${key}`);
    if (input) input.oninput = () => { chosen[key] = input.value; shown = PAGE_SIZE; draw(); };
  }
  $("interview").onchange = () => setSetting("interview", $("interview").checked ? "1" : "");
  $("f-random").onclick = () => (location.hash = linkTo(matches[Math.floor(Math.random() * matches.length)]));
  draw();
}

export function showPractice(catalog, attempts, topic) {
  library({
    kind: "practice", title: "Practice", items: catalog.questions, groups: STAGES.map((s, i) => ({ name: `${i + 1}. ${s.name}`, topics: s.topics })), catalog, attempts, topic,
    lead: catalog.hasBank ? "Every question, easiest first."
      : `The ${catalog.questions.length} built-in questions, easiest first. On your own computer, <code>python3 tools/import_bank.py</code> adds thousands more.`,
  });
}

export function showReal(catalog, attempts, topic) {
  library({
    kind: "real", title: "Real world", items: [...catalog.exercises, ...catalog.bugs], groups: [{ topics: realTopics(catalog) }], catalog, attempts, topic,
    lead: "Small programs to debug, extend, build and design.",
    suggested: nextUp(catalog, attempts, true, 1)[0]?.item,
  });
}

// ---- readings ----
/** All readings, or one of them. Returns false if there is no such reading. */
export function showRead(catalog, name, about) {
  if (!name) {
    const list = (topics) => `<ul class="readings">${topics.map((t) => `<li><a href="${readLink(t)}">${escapeHtml(t)}</a></li>`).join("")}</ul>`;
    page.innerHTML = `<div class="page"><h1>Read</h1>
      <p class="lead">Five minutes on each topic, with examples to run.</p>
      <h2>When something goes wrong</h2>${list(topicsOf(ERRORS_GUIDE))}
      ${STAGES.map((s, i) => `<h2>${i + 1}. ${s.name}</h2>${list(s.topics)}`).join("")}
      <h2>Real world</h2>${list(REAL_TOPICS)}</div>`;
    return true;
  }
  const topic = topicsOf(name).at(-1);
  if (!topic) return false;
  const order = [...CATEGORIES, ...REAL_TOPICS];
  const next = order[order.indexOf(topic) + 1];
  const real = REAL_TOPICS.includes(topic);
  page.innerHTML = `<div class="page"><p class="back"><a href="#/read">All readings</a></p>
    <article id="guide" class="markdown reading"><p>Loading…</p></article>
    ${name === ERRORS_GUIDE ? "" : `<p><a class="button" href="#/${real ? "real" : "practice"}?topic=${encodeURIComponent(topic)}">Practice ${escapeHtml(topic)}</a>
      ${next ? `<a class="skip" href="${readLink(next)}">Next reading: ${escapeHtml(next)}</a>` : ""}</p>`}</div>`;
  const article = $("guide");
  document.title = `${topic} | Learno`;
  showGuide(article, name, MISTAKE_SECTIONS[about], () => article.isConnected);
  return true;
}
