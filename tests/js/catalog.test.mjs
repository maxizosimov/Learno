import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { test } from "node:test";

const web = new URL("../../web/", import.meta.url);
// Serve web/ the way a static site would: no server, so no question bank.
globalThis.fetch = async (path) => {
  try {
    // Git may check files out with Windows line endings.
    const text = (await readFile(new URL(path, web), "utf8")).replaceAll("\r\n", "\n");
    return { ok: true, status: 200, json: async () => JSON.parse(text), text: async () => text };
  } catch {
    return { ok: false, status: 404 };
  }
};
const { CATEGORIES, REAL_TOPICS, linkTo, loadCatalog, loadItem } = await import("../../web/catalog.js");
const catalog = await loadCatalog();

test("the site works without the question bank", () => {
  assert.equal(catalog.hasBank, false);
  assert.equal(catalog.questions.filter((q) => q.difficulty !== "Basic").length, 75);
  assert.ok(catalog.questions.filter((q) => q.difficulty === "Basic").length >= 140);
  assert.equal(catalog.exercises.length, 40);
  assert.equal(catalog.bugs.length, 0);
});

test("every item has what the lists show", () => {
  for (const item of [...catalog.questions, ...catalog.exercises]) {
    assert.ok(Array.isArray(item.companies), item.slug);
    assert.ok(Array.isArray(item.tags), item.slug);
    assert.equal(typeof item.order, "number", item.slug);
    assert.ok([...CATEGORIES, ...REAL_TOPICS].includes(item.topic), item.slug);
    assert.match(linkTo(item), /^#\/(practice|real)\/[\w-]+$/);
  }
});

test("items open", async () => {
  assert.ok((await loadItem(catalog.questions[0])).testsText);
  for (const item of catalog.exercises) {
    const { files, tests, checklist, topic } = await loadItem(item);
    assert.ok(Object.keys(files).length, item.slug);
    assert.ok(topic === "System design" ? checklist.length : tests.visible && tests.hidden, item.slug);
  }
});

test("every topic and every kind of mistake leads to a reading", async () => {
  const { guideFor, loadGuide, loadGuideIndex, MISTAKE_SECTIONS } = await import("../../web/guides.js");
  const { MISTAKES } = await import("../../web/skills.js");
  await loadGuideIndex();
  for (const topic of [...CATEGORIES, ...REAL_TOPICS, "Bug hunts"]) assert.match(await loadGuide(guideFor(topic)), /^# /, topic);
  const errors = await loadGuide("errors");
  assert.deepEqual(Object.keys(MISTAKE_SECTIONS), Object.keys(MISTAKES));
  for (const heading of Object.values(MISTAKE_SECTIONS)) assert.ok(errors.includes(`\n## ${heading}\n`), heading);
});
