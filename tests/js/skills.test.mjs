import assert from "node:assert/strict";
import { test } from "node:test";
import { basicsProgress, classifyMistake, commonMistakes, isClean, learningPath, recommend, RETRY_AFTER, skillMap } from "../../web/skills.js";

const TOPICS = ["Arrays", "Trees", "Graphs"];
const STAGES = [{ topics: ["Arrays"] }, { topics: ["Trees", "Graphs"] }];
const NOW = 1_800_000_000_000;
let clock = NOW - 1_000_000;
const attempt = (slug, changes = {}) => ({
  slug, topic: "Arrays", difficulty: "Easy", tags: [], solved: true, coach: 0, tries: 0, seconds: 60, at: (clock += 1000), ...changes,
});
const item = (slug, changes = {}) => ({ slug, title: slug, topic: "Arrays", difficulty: "Easy", tags: [], popularity: 0, ...changes });
const result = (changes) => ({ status: "Wrong Answer", message: null, passed: 0, total: 2, cases: [], ...changes });
const failing = (changes) => ({ passed: false, input: { nums: [1, 2, 3] }, ...changes });

test("mistakes are sorted into kinds", () => {
  const kind = (r) => classifyMistake(result(r));
  assert.equal(kind({ status: "Accepted" }), null);
  assert.equal(kind({ status: "Time Limit Exceeded", message: "too long" }), "slow");
  assert.equal(kind({ status: "Compile Error", message: "  x\nSyntaxError: expected ':'" }), "syntax");
  assert.equal(kind({ status: "Compile Error", message: "x\nNameError: foo" }), "names");
  assert.equal(kind({ cases: [failing({ error: "x\nIndexError: list index out of range\n" })] }), "bounds");
  assert.equal(kind({ cases: [failing({ error: "    raise TypeError\nKeyError: 3" })] }), "bounds");
  assert.equal(kind({ cases: [failing({ error: "TypeError: bad" })] }), "types");
  assert.equal(kind({ cases: [failing({ error: "RecursionError: deep" })] }), "recursion");
  assert.equal(kind({ cases: [failing({})] }), "logic");
  assert.equal(kind({ passed: 9, total: 10, cases: [failing({ input: { nums: [] } })] }), "edge");
  assert.equal(kind({ passed: 0, total: 10, cases: [failing({ input: { nums: [] } })] }), "logic");
});

test("a clean solve is alone, in few tries and in time", () => {
  assert.ok(isClean(attempt("a", { tries: 2, seconds: 15 * 60 })));
  for (const spoil of [{ solved: false }, { coach: 1 }, { tries: 3 }, { seconds: 15 * 60 + 1 }]) assert.ok(!isClean(attempt("a", spoil)));
  assert.ok(isClean(attempt("a", { difficulty: "Hard", seconds: 50 * 60 })));
  assert.ok(!isClean(attempt("a", { minutes: 5, seconds: 301 })));
});

test("three clean solves in the last five clear a level", () => {
  const two = [attempt("a"), attempt("b"), attempt("c", { solved: false })];
  assert.equal(skillMap(two, TOPICS)[0].current, "Easy");
  assert.equal(skillMap([...two, attempt("d")], TOPICS)[0].current, "Medium");
  const slipped = [...two, attempt("d"), ...["e", "f", "g"].map((s) => attempt(s, { solved: false }))];
  assert.equal(skillMap(slipped, TOPICS)[0].current, "Easy");
});

test("solving the same question again doesn't count twice", () => {
  assert.equal(skillMap([attempt("a"), attempt("a"), attempt("a")], TOPICS)[0].levels[0].clean, 1);
  assert.equal(skillMap([attempt("a", { solved: false }), attempt("a")], TOPICS)[0].levels[0].clean, 1);
});

test("clearing Medium finishes a topic, even without Easy", () => {
  const [arrays] = skillMap(["a", "b", "c"].map((s) => attempt(s, { difficulty: "Medium" })), TOPICS);
  assert.ok(arrays.done && arrays.levels[0].cleared);
  assert.equal(arrays.current, "Hard");
});

const slugs = (items, attempts, stages = STAGES, count = 4) => recommend(items, attempts, stages, NOW, count).map((p) => p.item.slug);
const step = (n, changes = {}) => item(`s${n}`, { topic: "Loops", difficulty: "Basic", order: n, ...changes });
const stepDone = (n, changes = {}) => attempt(`s${n}`, { topic: "Loops", difficulty: "Basic", ...changes });
const COURSE = [{ topics: ["Loops"] }, ...STAGES];
const steps = [5, 3, 1, 4, 2, 6].map((n) => step(n));

test("basics come first, step by step", () => {
  const items = [item("a", { popularity: 99 }), ...steps];
  assert.deepEqual(slugs(items, [], COURSE), ["s1", "s2", "a"]);
  assert.deepEqual(slugs(items, [stepDone(1), stepDone(2, { solved: false, at: NOW })], COURSE), ["s3", "s4", "a"]);
  assert.match(recommend(items, [], COURSE, NOW)[0].reason, /step 1 of 6/);
});

test("clean solves of the last three steps finish a basics topic", () => {
  const items = [item("a"), ...steps];
  const gate = [4, 5, 6].map((n) => stepDone(n));
  assert.ok(basicsProgress(items, gate, "Loops").done);
  assert.deepEqual(slugs(items, gate, COURSE), ["a"]);
  assert.ok(!basicsProgress(items, [...gate.slice(0, 2), stepDone(6, { coach: 1 })], "Loops").done);
  assert.ok(!basicsProgress(items, [1, 2, 3].map((n) => stepDone(n)), "Loops").done);
  const old = stepDone(1, { solved: false, at: NOW - 2 * RETRY_AFTER });
  assert.deepEqual(slugs(items, [old, ...gate], COURSE), ["a"], "old misses don't come back once the topic is finished");
});

test("extra practice helps when stuck and after the steps, but doesn't count as a step", () => {
  const items = [...steps, step(0, { slug: "x1", extra: true }), step(1, { slug: "x2", extra: true })];
  assert.deepEqual(slugs(items, [], COURSE), ["s1", "s2"]);
  assert.equal(basicsProgress(items, [], "Loops").steps.length, 6);
  const miss = (n) => stepDone(n, { solved: false, at: NOW - 10 + n });
  assert.deepEqual(slugs(items, [miss(1)], COURSE), ["s2", "s3"]);
  assert.deepEqual(slugs(items, [miss(1), miss(2)], COURSE), ["x1", "s3"]);
  assert.deepEqual(slugs(items, [1, 2, 3, 4, 5, 6].map(miss), COURSE), ["x1", "x2"]);
});

test("a stage goes through every topic's Easy before any Medium, and Hard comes last", () => {
  const items = ["Arrays", "Trees", "Graphs"].flatMap((topic) => ["Hard", "Medium", "Easy"].map((difficulty) => item(`${topic}-${difficulty}`, { topic, difficulty })));
  assert.deepEqual(learningPath(items, [], STAGES).map((p) => `${p.topic} ${p.level}`), [
    "Arrays Easy", "Arrays Medium", "Trees Easy", "Graphs Easy", "Trees Medium", "Graphs Medium", "Arrays Hard", "Trees Hard", "Graphs Hard",
  ]);
  const done = ["x", "y", "z"].map((s) => attempt(s, { difficulty: "Medium" }));
  assert.equal(slugs(items, done)[0], "Trees-Easy");
});

test("struggling keeps you on the topic instead of moving you on", () => {
  const items = [item("a1"), item("a2"), item("t", { topic: "Trees" })];
  const run = ["x", "y", "z"].map((s) => attempt(s, { solved: false, at: NOW - 10 }));
  assert.equal(slugs(items, run)[0], "a1");
});

test("each clean solve moves on from the easiest third of a level", () => {
  const items = [1, 2, 3, 4, 5, 6].map((n) => item(`q${n}`, { order: n, popularity: n }));
  assert.equal(slugs(items, [])[0], "q2");
  assert.equal(slugs(items, [attempt("x")])[0], "q4");
  assert.equal(slugs(items, [attempt("x"), attempt("y")])[0], "q6");
});

test("questions like the ones you struggled with come first", () => {
  const items = [item("plain", { popularity: 5 }), item("similar", { tags: ["Prefix Sum"] }), ...["h1", "h2", "h3", "h4"].map((s) => item(s, { order: 9 }))];
  const history = [attempt("x", { solved: false, tags: ["Prefix Sum"], at: NOW })];
  assert.equal(slugs(items, history)[0], "similar");
});

test("unfinished questions come back after three days, one at a time", () => {
  const items = [item("old"), item("older"), item("next")];
  const old = attempt("old", { solved: false, at: NOW - RETRY_AFTER });
  assert.equal(slugs(items, [old])[0], "old");
  assert.notEqual(slugs(items, [{ ...old, at: NOW - RETRY_AFTER + 1 }])[0], "old");
  const older = attempt("older", { solved: false, at: NOW - 2 * RETRY_AFTER });
  const justRetried = [attempt("z", { at: NOW - 5000 }), attempt("z", { at: NOW - 1000 })];
  const picks = recommend(items, [old, older, ...justRetried], STAGES, NOW);
  assert.equal(picks[0].item.slug, "next");
  assert.equal(picks.filter((p) => p.why === "retry").length, 1);
});

test("it copes when every question has been tried, or there are none", () => {
  assert.deepEqual(recommend([], [], STAGES, NOW), []);
  assert.deepEqual(recommend([item("a")], [attempt("a", { at: NOW })], STAGES, NOW), []);
});

test("common mistakes are counted across attempts", () => {
  const history = [attempt("a", { mistakes: { syntax: 1, edge: 2 } }), attempt("b", { mistakes: { edge: 1 } }), attempt("c")];
  assert.deepEqual(commonMistakes(history), [["edge", 3], ["syntax", 1]]);
});
