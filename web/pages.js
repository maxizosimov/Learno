// The pages around the workspace: home, the question library and the real-world exercises.
import { CATEGORIES, GROUPS, linkTo, REAL_TOPICS, STAGES } from "./catalog.js";
import { describePattern } from "./coach.js";
import { ERRORS_GUIDE, mistakeLink, MISTAKE_SECTIONS, readLink, showGuide, topicsOf } from "./guides.js";
import { escapeHtml, formatClock, getSetting, setSetting } from "./html.js";
import { renderMarkdown } from "./markdown.js";
import {
  ALL_LEVELS, basicsProgress, CHECKPOINT, commonMistakes, isClean, latestAttempts, learningPath, LEVELS, MISTAKES, NEEDED, recommend,
  skillMap, targetMinutes, whyNotClean, WINDOW,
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
const markOf = (a) => (!a ? "" : isClean(a) ? "clean" : a.solved ? "helped" : "missed");
const MARK_TEXT = { "": "Not tried", clean: "Clean solve", helped: "Solved, not clean", missed: "Not solved" };
const slot = (a) => {
  const mark = markOf(a);
  const text = a ? `${a.title}: ${MARK_TEXT[mark]}` : MARK_TEXT[mark];
  return `<span class="slot ${mark}" role="img" aria-label="${escapeHtml(text)}" title="${escapeHtml(text)}"></span>`;
};
const facts = (item) => (item.difficulty === "Basic" ? "Take your time" : `${item.difficulty}, ${escapeHtml(item.topic)}, aim for ${targetMinutes(item)} minutes`);

function skillTable(items, attempts, topics, current, link) {
  const skills = new Map(skillMap(attempts, topics).map((s) => [s.topic, s]));
  const levels = topics.some((t) => !isBasicTopic(items, t));
  const body = topics.map((topic) => {
    const s = skills.get(topic);
    const basics = isBasicTopic(items, topic) && basicsProgress(items, attempts, topic);
    const cells = basics
      ? `<td colspan="3"><span class="slots steps${basics.done ? " cleared" : ""}">${basics.steps.map(({ item, attempt }, i) =>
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
export function showHome(catalog, attempts) {
  const [first, ...others] = nextUp(catalog, attempts);
  const here = learningPath(pathItems(catalog), attempts, STAGES).find((p) => !p.cleared && p.items.length)?.topic;
  const stages = stageProgress(catalog.questions, attempts);
  const now = Math.max(0, stages.findIndex((s) => s.topics.includes(here)));
  // Debugging someone else's code comes after writing your own.
  const ready = stages[0].done || attempts.some((a) => a.kind !== "question");
  const real = nextUp(catalog, attempts, true, 2);
  const steps = first?.item.difficulty === "Basic" ? basicsProgress(catalog.questions, attempts, first.item.topic).steps.map((s) => s.item) : [];
  const gate = steps.length && !steps.slice(-CHECKPOINT).some((i) => i.slug === first.item.slug) && steps.at(-CHECKPOINT);
  const list = (picks) =>
    `<ul class="others">${picks.map((p) => `<li><a href="${linkTo(p.item)}">${escapeHtml(p.item.title)}</a><small>${p.item.difficulty}. ${escapeHtml(p.reason)}</small></li>`).join("")}</ul>`;
  const mistakes = commonMistakes(attempts).slice(0, 5);
  const most = mistakes[0]?.[1] ?? 1;
  const recent = latestAttempts(attempts).slice(-8).reverse();

  page.innerHTML = `<div class="page">
    <div class="toolbar"><label>Preparing for <select id="focus">${focusOptions(catalog.companies, getSetting("focus"))}</select></label></div>
    ${catalog.hasBank ? "" : `<p class="notice">You have the ${catalog.questions.length} built-in questions. Run <code>python3 tools/import_bank.py</code> and start Learno with <code>./start.sh</code> to add thousands more with company labels.</p>`}
    <section class="next">
      <div class="next-main">
        ${first ? `<p class="why">Stage ${now + 1} of ${STAGES.length}: ${STAGES[now].name}</p><p class="why">${escapeHtml(first.reason)}</p>
          <h1>${escapeHtml(first.item.title)}</h1>
          <p class="facts">${facts(first.item)}</p>
          ${stuckOn(attempts, first.item.topic) ? `<p class="notice">${escapeHtml(first.item.topic)} has been hard lately. Ten minutes of reading usually helps more than another try.</p>` : ""}
          <a class="button" href="${linkTo(first.item)}">Start</a>
          <a class="skip" href="${readLink(first.item.topic)}">Read about ${escapeHtml(first.item.topic)}</a>
          ${gate ? `<a class="skip" href="${linkTo(gate)}">Too easy? Try the checkpoint</a>` : ""}`
        : `<h1>You've tried everything here</h1><p class="facts">Choose another company above, or pick any question to do again.</p><a class="button" href="#/practice">See all questions</a>`}
        ${ready ? `<div class="next-real"><h2>Or something from the real world</h2>${list(real)}</div>` : ""}
      </div>
      <div class="next-others"><h2>Coming up</h2>${list(others)}</div>
    </section>

    <h2>Your path</h2>
    <p class="lead">Work from top to bottom. A clean solve is on time, without the coach, with at most two failed submits. In the basics, solving the last ${CHECKPOINT} steps cleanly finishes a topic. After that, ${NEEDED} clean solves out of your last ${WINDOW} clear a level, and clearing Medium finishes a topic.</p>
    <ol class="path">${stages.map((s, i) => `<li><details${i === now ? " open" : ""}>
      <summary><span class="stage">${i + 1}. ${s.name}</span> <span class="count">${s.done ? "Done" : `${s.n} of ${s.topics.length} topics done`}</span><small>${s.about}</small></summary>
      ${skillTable(catalog.questions, attempts, s.topics, here, (t) => `#/practice?topic=${encodeURIComponent(t)}`)}</details></li>`).join("")}
      <li><details${ready && stages[0].done ? " open" : ""}><summary><span class="stage">Real world</span> <span class="count">Any time after stage 1</span><small>Debug, extend, build and design small programs.</small></summary>
      ${skillTable([], attempts, realTopics(catalog), null, (t) => `#/real?topic=${encodeURIComponent(t)}`)}</details></li></ol>
    <p class="legend">${Object.entries(MARK_TEXT).reverse().map(([m, text]) => `<span><span class="slot ${m}"></span>${text}</span>`).join("")}</p>

    <h2>What trips you up</h2>
    ${mistakes.length ? `<ul class="mistakes">${mistakes.map(([kind, n]) => `<li><a href="${mistakeLink(kind)}">${MISTAKES[kind] ?? escapeHtml(kind)}</a><span class="bar" style="width:${(100 * n) / most}%"></span><span class="count">${n}</span></li>`).join("")}</ul>
      <button id="explain">Explain my pattern</button> <span id="explain-status" role="status"></span><div id="pattern" class="markdown"></div>`
    : `<p class="lead">Mistakes from your runs and submits are counted here.</p>`}

    ${recent.length ? `<h2>Recent work</h2>${rows(recent.map((a) => ({ item: { ...a, companies: [] }, attempt: a })), true)}` : ""}
  </div>`;

  $("focus").onchange = () => {
    setSetting("focus", $("focus").value);
    showHome(catalog, attempts);
    $("focus").focus();
  };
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

function library({ kind, title, lead, items, groups, catalog, attempts, topic }) {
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
    <div class="toolbar">
      <input id="f-search" type="search" placeholder="Search titles and topics" aria-label="Search" value="${escapeHtml(chosen.search)}">
      <select id="f-topic" aria-label="Topic">${option("", "All topics", chosen.topic)}${groups.map((g) => (g.name ? `<optgroup label="${escapeHtml(g.name)}">` : "") + g.topics.map((t) => option(t, t, chosen.topic)).join("") + (g.name ? "</optgroup>" : "")).join("")}</select>
      <select id="f-level" aria-label="Level">${option("", "All levels", chosen.level)}${levels.map((l) => option(l, l, chosen.level)).join("")}</select>
      ${kind === "practice" && catalog.companies.length ? `<select id="f-focus" aria-label="Company">${focusOptions(catalog.companies, chosen.focus)}</select>` : ""}
      <select id="f-status" aria-label="Progress">${option("", "Any progress", chosen.status)}${Object.entries(STATUSES).map(([v, l]) => option(v, l, chosen.status)).join("")}</select>
      ${kind === "practice" && catalog.companies.length ? `<select id="f-sort" aria-label="Order">${option("", "Easiest first", chosen.sort)}${option("asked", "Most asked first", chosen.sort)}</select>` : ""}
    </div>
    <div class="toolbar"><label title="A countdown, no coach, and failed hidden tests don't show their input"><input id="interview" type="checkbox"${getSetting("interview") ? " checked" : ""}> Interview conditions</label>
      <span class="spacer"></span><button id="f-random">Surprise me</button></div>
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
    lead: catalog.companies.length
      ? "Easiest first, from Python basics to hard interview questions. Company names come from public lists of what candidates say they were asked, so treat them as a guide."
      : "Easiest first, from Python basics to hard interview questions.",
  });
}

export function showReal(catalog, attempts, topic) {
  library({
    kind: "real", title: "Real world", items: [...catalog.exercises, ...catalog.bugs], groups: [{ topics: realTopics(catalog) }], catalog, attempts, topic,
    lead: "Small programs to debug, extend, build and design, like the practical rounds that startups and big companies use.",
  });
}

// ---- readings ----
/** All readings, or one of them. Returns false if there is no such reading. */
export function showRead(catalog, name, about) {
  if (!name) {
    const list = (topics) => `<ul class="readings">${topics.map((t) => `<li><a href="${readLink(t)}">${escapeHtml(t)}</a></li>`).join("")}</ul>`;
    page.innerHTML = `<div class="page"><h1>Read</h1>
      <p class="lead">A short explanation for every topic, with examples to copy and run. Each takes about five minutes. The best time is before you start a topic, and again when you're stuck.</p>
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
