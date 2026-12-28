import assert from "node:assert/strict";
import { test } from "node:test";
import { buildPath } from "../../web/path.js";
import { recommend, RETRY_AFTER } from "../../web/skills.js";

const STAGES = [{ name: "Basics", topics: ["Loops", "Lists"] }, { name: "Patterns", topics: ["Arrays"] }];
const NOW = 1_800_000_000_000;
let clock = NOW - 1_000_000;
const many = (topic, difficulty, n) =>
  Array.from({ length: n }, (_, i) => ({ slug: `${topic}-${difficulty}-${i + 1}`, title: `${topic} ${i + 1}`, topic, difficulty, tags: [], popularity: 0, order: i }));
const EXTRA = { ...many("Loops", "Basic", 1)[0], slug: "extra", title: "Extra", order: 99, extra: true };
const ITEMS = [...many("Loops", "Basic", 6), EXTRA, ...many("Lists", "Basic", 6), ...many("Arrays", "Easy", 9), ...many("Arrays", "Medium", 9), ...many("Arrays", "Hard", 3)];
const solve = (slug, changes = {}) => {
  const { topic, difficulty, title } = ITEMS.find((i) => i.slug === slug);
  return { slug, title, topic, difficulty, tags: [], solved: true, coach: 0, tries: 0, seconds: 60, at: (clock += 1000), ...changes };
};
const build = (attempts) => {
  const first = recommend(ITEMS, attempts, STAGES, NOW, 1)[0];
  const stages = buildPath(ITEMS, attempts, STAGES, first);
  return { first, stages, units: stages.flatMap((s) => s.units) };
};
const BASICS = ["Loops", "Lists"].flatMap((t) => [4, 5, 6].map((n) => `${t}-Basic-${n}`));

/** Whatever happened so far, there is exactly one place to press, and it is the recommended question. */
function oneStart({ first, units }) {
  const starts = units.flatMap((u) => u.steps.filter((s) => s.start).map((s) => [u, s]));
  assert.equal(starts.length, 1);
  assert.equal(starts[0][1].item.slug, first.item.slug);
  assert.deepEqual(units.filter((u) => u.current), [starts[0][0]]);
  for (const u of units) assert.equal(new Set(u.steps.map((s) => s.item.slug)).size, u.steps.length, "no step twice");
  return starts[0];
}

test("a new learner starts at the first step", () => {
  const path = build([]);
  const [unit, step] = oneStart(path);
  assert.deepEqual(path.stages.map((s) => s.name), ["Basics", "Patterns", "Hard questions"]);
  assert.equal(unit.topic, "Loops");
  assert.equal(unit.steps.indexOf(step), 0);
  assert.deepEqual(unit.steps.map((s) => s.checkpoint), [false, false, false, true, true, true]);
});

test("solved steps are marked and the start moves on", () => {
  const [unit, step] = oneStart(build([solve("Loops-Basic-1"), solve("Loops-Basic-2", { coach: 1 })]));
  assert.deepEqual(unit.steps.map((s) => s.mark), ["clean", "helped", "", "", "", ""]);
  assert.equal(unit.steps.indexOf(step), 2);
  assert.equal(unit.clean, 1);
});

test("extra practice shows up before the next step after two bad ones", () => {
  const [unit, step] = oneStart(build([solve("Loops-Basic-1", { solved: false }), solve("Loops-Basic-2", { solved: false })]));
  assert.equal(step.item.slug, "extra");
  assert.equal(unit.steps.indexOf(step), 2);
  assert.equal(unit.total, 6);
});

test("clearing the checkpoint finishes a unit and opens the next", () => {
  const path = build(BASICS.slice(0, 3).map((s) => solve(s)));
  assert.equal(oneStart(path)[0].topic, "Lists");
  assert.ok(path.units[0].done);
  assert.ok(!path.stages[0].done);
});

test("after the basics, a unit is three clean solves at one level", () => {
  const basics = BASICS.map((s) => solve(s));
  const fresh = build(basics);
  const [unit] = oneStart(fresh);
  assert.ok(fresh.stages[0].done);
  assert.deepEqual([unit.topic, unit.level, unit.steps.length, unit.total], ["Arrays", "Easy", 3, 3]);
  const [second, step] = oneStart(build([...basics, solve("Arrays-Easy-1")]));
  assert.deepEqual([second.steps.length, second.steps.indexOf(step), second.clean], [3, 1, 1]);
  const [third] = oneStart(build([...basics, ...[1, 4, 7].map((n) => solve(`Arrays-Easy-${n}`))]));
  assert.equal(third.level, "Medium");
});

test("a retry goes where you are now, even from an earlier unit", () => {
  const old = solve("Loops-Basic-1", { solved: false, at: NOW - RETRY_AFTER - 1 });
  const [unit, step] = oneStart(build([old, solve("Loops-Basic-2")]));
  assert.deepEqual([unit.topic, step.mark, unit.steps.length], ["Loops", "missed", 6]);
});

test("with nothing left to recommend there is no start", () => {
  assert.ok(buildPath(ITEMS, [], STAGES, undefined).every((s) => s.units.every((u) => !u.current && u.steps.every((x) => !x.start))));
});
