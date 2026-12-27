// The readings: one page per topic, and one about errors with a section for each kind of mistake.
import { renderMarkdown } from "./markdown.js";

export const ERRORS_GUIDE = "errors";
/** The heading in the errors reading for each kind of mistake. */
export const MISTAKE_SECTIONS = {
  syntax: "Syntax errors",
  names: "Names and missing methods",
  types: "Mixed-up types",
  bounds: "Past the end, or a missing key",
  recursion: "Recursion that never stops",
  slow: "Too slow",
  edge: "Edge cases",
  logic: "Wrong logic",
};

let index; // topic -> file name
export async function loadGuideIndex() {
  const res = await fetch("guides/index.json");
  if (!res.ok) throw new Error(`guides/index.json: HTTP ${res.status}`);
  return (index = await res.json());
}

export const guideFor = (topic) => index[topic];
export const topicsOf = (name) => Object.keys(index).filter((t) => index[t] === name);
export const readLink = (topic) => `#/read/${guideFor(topic)}`;
export const mistakeLink = (kind) => `#/read/${ERRORS_GUIDE}?about=${kind}`;

export async function loadGuide(name) {
  const res = await fetch(`guides/${name}.md`);
  if (!res.ok) throw new Error(`The reading didn't load: HTTP ${res.status}`);
  return res.text();
}

/** Show a reading inside an element, scrolled to a section if there is one. */
export async function showGuide(element, name, section, stillWanted = () => true) {
  let html;
  try {
    html = renderMarkdown(await loadGuide(name));
  } catch (err) {
    html = "";
    if (stillWanted()) element.textContent = err.message;
  }
  if (!html || !stillWanted()) return;
  element.innerHTML = html;
  // Outside pages open next to Learno, so your code and the timer stay where they are.
  for (const a of element.querySelectorAll("a[href^='https:']")) Object.assign(a, { target: "_blank", rel: "noopener" });
  const heading = section && [...element.querySelectorAll("h2")].find((h) => h.textContent === section);
  heading?.scrollIntoView();
}
