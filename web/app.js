// Starts the app and shows the page for the address after the #.
import { linkTo, loadCatalog } from "./catalog.js";
import { loadGuideIndex } from "./guides.js";
import { escapeHtml } from "./html.js";
import { nextAfter, showHome, showPractice, showProgress, showRead, showReal } from "./pages.js";
import { listAttempts, saveAttempt } from "./store.js";
import { closeWork, initWorkbench, openWork } from "./workbench.js";

const $ = (id) => document.getElementById(id);
let catalog;
let attempts = [];
let items; // slug -> catalog item
let visits = 0; // ignores a slow page if you've already gone somewhere else

/** Keep the attempt in memory and store it. Resolves to whether it was stored. */
function record(attempt) {
  const i = attempts.findIndex((a) => a.id === attempt.id);
  if (i < 0) attempts.push(attempt);
  else attempts[i] = attempt;
  return saveAttempt(attempt);
}

async function route() {
  const visit = ++visits;
  const [path, query = ""] = location.hash.replace(/^#\/?/, "").split("?");
  const [view, ...rest] = path.split("/");
  const slug = decodeURIComponent(rest.join("/"));
  const params = new URLSearchParams(query);
  const topic = params.get("topic");

  // Addresses from before there were pages: #two_sum
  if (view && !["practice", "real", "read", "progress"].includes(view)) {
    location.replace(items.has(view) ? linkTo(items.get(view)) : "#/");
    return;
  }
  await closeWork();
  if (visit !== visits) return;

  const item = !["read", "progress"].includes(view) && slug && items.get(slug);
  const working = Boolean(item);
  $("page").hidden = working;
  $("workspace").hidden = $("work-controls").hidden = !working;
  const active = item ? (item.kind === "question" ? "practice" : "real") : view || "home";
  for (const a of document.querySelectorAll("#main-nav a")) {
    if (a.dataset.view === active) a.setAttribute("aria-current", "page");
    else a.removeAttribute("aria-current");
  }
  document.title = item ? `${item.title} | Learno` : "Learno";
  scrollTo(0, 0); // on narrow screens the window scrolls, not the page
  if (item) return openWork(item);

  $("page").scrollTop = 0;
  if (view === "read") {
    if (!showRead(catalog, slug, params.get("about"))) fail("There's no such reading", "Choose Read above to see all of them.");
  } else if (slug) fail("That question isn't here", "It may be in the question bank, which only works when Learno runs on your computer.");
  else if (view === "practice") showPractice(catalog, attempts, topic);
  else if (view === "real") showReal(catalog, attempts, topic);
  else if (view === "progress") showProgress(catalog, attempts);
  else showHome(catalog, attempts);
}

function fail(title, detail) {
  $("page").innerHTML = `<div class="page"><h1>${escapeHtml(title)}</h1><p class="lead">${escapeHtml(detail)}</p><a class="button" href="#/">Go home</a></div>`;
}

$("page").innerHTML = `<div class="page"><p class="lead">Loading…</p></div>`;
try {
  [catalog, attempts] = await Promise.all([loadCatalog(), listAttempts(), loadGuideIndex()]);
  items = new Map([...catalog.questions, ...catalog.bugs, ...catalog.exercises].map((i) => [i.slug, i]));
  initWorkbench({ record, latest: (slug) => attempts.findLast((a) => a.slug === slug), next: (item) => nextAfter(catalog, attempts, item) });
  window.addEventListener("hashchange", route);
  await route();
} catch (err) {
  fail("Learno couldn't start", err.message);
}
