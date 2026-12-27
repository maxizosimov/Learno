// Works out what you're good and bad at from your attempts, and what to do next.
// Fixed rules, no model: the same attempts always give the same answer.

export const LEVELS = ["Easy", "Medium", "Hard"];
export const ALL_LEVELS = ["Basic", ...LEVELS];
export const CHECKPOINT = 3; // the last steps of a basics topic; solving these cleanly finishes it
export const WINDOW = 5; // the latest questions that count at each level…
export const NEEDED = 3; // …and how many of them must be clean to clear it
export const MAX_TRIES = 2; // failed submits allowed in a clean solve
const DAY = 24 * 60 * 60 * 1000;
export const RETRY_AFTER = 3 * DAY;

/** Minutes a clean solve may take. Real-world exercises bring their own limit. */
export const targetMinutes = (item) => item.minutes ?? { Basic: 20, Easy: 15, Medium: 30, Hard: 50 }[item.difficulty] ?? 30;

export const MISTAKES = {
  syntax: "Syntax errors",
  names: "Wrong names or missing methods",
  types: "Mixing up types",
  bounds: "Going past the end, or missing keys",
  recursion: "Recursion that never stops",
  slow: "Too slow",
  edge: "Edge cases",
  logic: "Wrong logic",
};

const ERRORS = [
  ["syntax", /\b(SyntaxError|IndentationError|TabError)\b/],
  ["names", /\b(NameError|UnboundLocalError|AttributeError|ImportError|ModuleNotFoundError)\b/],
  ["bounds", /\b(IndexError|KeyError|StopIteration)\b|pop from (an )?empty/],
  ["recursion", /\bRecursionError\b/],
  ["types", /\b(TypeError|ValueError|ZeroDivisionError|OverflowError)\b/],
];

const isSmall = (value) => value == null || value === "" || value === 0 || (Array.isArray(value) && value.length <= 1);

/** The kind of mistake behind a failed result, or null if it passed. */
export function classifyMistake(result) {
  if (result.status === "Accepted") return null;
  if (result.status === "Time Limit Exceeded") return "slow";
  const failed = result.cases.filter((c) => !c.passed);
  const text = result.message ?? failed.find((c) => c.error)?.error;
  if (text) {
    const last = text.trim().split("\n").at(-1); // the exception itself, not code quoted in the traceback
    return ERRORS.find(([, pattern]) => pattern.test(last))?.[0] ?? "logic";
  }
  // Mostly right, and the first failure is a tiny input: an edge case was missed.
  const input = Object.values(failed[0]?.input ?? {});
  return result.passed >= result.total / 2 && input.some(isSmall) ? "edge" : "logic";
}

/** Solved alone, in a few tries and in time. */
export function isClean(attempt) {
  return attempt.solved && !attempt.coach && attempt.tries <= MAX_TRIES && attempt.seconds <= targetMinutes(attempt) * 60;
}

/** Why a solved attempt wasn't clean, or null if it was. */
export function whyNotClean(a) {
  if (isClean(a)) return null;
  if (a.coach) return "you used the coach";
  if (a.tries > MAX_TRIES) return `it took ${a.tries + 1} submits`;
  return `it took longer than ${targetMinutes(a)} minutes`;
}

/** The latest attempt at each question, oldest first. */
export function latestAttempts(attempts) {
  const latest = new Map();
  for (const a of [...attempts].sort((x, y) => x.at - y.at)) {
    latest.delete(a.slug);
    latest.set(a.slug, a);
  }
  return [...latest.values()];
}

/** For each topic: the recent marks per level, which levels are cleared, and the level to work on. */
export function skillMap(attempts, topics) {
  const latest = latestAttempts(attempts);
  return topics.map((topic) => {
    const levels = LEVELS.map((level) => {
      const marks = latest.filter((a) => a.topic === topic && a.difficulty === level).slice(-WINDOW);
      return { level, marks, clean: marks.filter(isClean).length };
    });
    levels.forEach((l) => (l.cleared = l.clean >= NEEDED));
    if (levels[2].cleared) levels[1].cleared = true; // clearing a level also shows the ones below it
    if (levels[1].cleared) levels[0].cleared = true;
    const current = levels.find((l) => !l.cleared) ?? levels[2];
    const seen = levels.reduce((n, l) => n + l.marks.length, 0);
    const clean = levels.reduce((n, l) => n + l.clean, 0);
    return { topic, levels, current: current.level, done: levels[1].cleared, seen, rate: seen ? clean / seen : null };
  });
}

/** [mistake, count], most common first, from the last `limit` attempts. */
export function commonMistakes(attempts, limit = 30) {
  const counts = {};
  for (const a of [...attempts].sort((x, y) => x.at - y.at).slice(-limit)) {
    for (const [kind, n] of Object.entries(a.mistakes ?? {})) counts[kind] = (counts[kind] ?? 0) + n;
  }
  return Object.entries(counts).sort((a, b) => b[1] - a[1]);
}

const byOrder = (a, b) => (a.order ?? 0) - (b.order ?? 0) || a.title.localeCompare(b.title);

/** The steps of a basics topic in order, each with its latest attempt, and whether the topic is finished. */
export function basicsProgress(items, attempts, topic) {
  const latest = new Map(latestAttempts(attempts).map((a) => [a.slug, a]));
  const steps = items
    .filter((i) => i.topic === topic && i.difficulty === "Basic" && !i.extra)
    .sort(byOrder)
    .map((item) => ({ item, attempt: latest.get(item.slug) }));
  const clean = (s) => Boolean(s.attempt && isClean(s.attempt));
  return { topic, steps, clean: steps.filter(clean).length, done: steps.length > 0 && steps.slice(-CHECKPOINT).every(clean) };
}

/**
 * Everything to clear, in order: stage by stage, and within a stage every topic's Easy before any Medium.
 * A basics topic is one part. The Hard questions come after all stages.
 */
export function learningPath(items, attempts, stages) {
  const skills = new Map(skillMap(attempts, stages.flatMap((s) => s.topics)).map((s) => [s.topic, s]));
  const pools = new Map();
  for (const item of items) {
    const key = `${item.topic}|${item.difficulty}`;
    if (!pools.has(key)) pools.set(key, []);
    pools.get(key).push(item);
  }
  const pool = (topic, level) => (pools.get(`${topic}|${level}`) ?? []).sort(byOrder);
  const isBasic = (topic) => pools.has(`${topic}|Basic`);
  const part = (topic, level) => {
    const { cleared, clean, marks } = skills.get(topic).levels[LEVELS.indexOf(level)];
    return { topic, level, items: pool(topic, level), cleared, clean, seen: marks.length };
  };
  const path = [];
  for (const { topics } of stages) {
    // Classes and recursion are needed for the topics right after them, so basics keep their place.
    for (const level of ["Easy", "Medium"]) {
      for (const topic of topics) {
        if (!isBasic(topic)) path.push(part(topic, level));
        else if (level === "Easy") {
          const { steps, done, clean } = basicsProgress(pool(topic, "Basic"), attempts, topic);
          path.push({ topic, level: "Basic", items: steps.map((s) => s.item), extras: pool(topic, "Basic").filter((i) => i.extra), cleared: done, clean, seen: steps.filter((s) => s.attempt).length });
        }
      }
    }
  }
  for (const topic of stages.flatMap((s) => s.topics)) if (!isBasic(topic)) path.push(part(topic, "Hard"));
  return path;
}

/**
 * What to do next: up to `count` picks of { item, why, reason }, best first.
 * `items` need slug, title, topic, difficulty, tags, popularity and order.
 */
export function recommend(items, attempts, stages, now, count = 4) {
  const latest = latestAttempts(attempts);
  const tried = new Set(latest.map((a) => a.slug));
  const bySlug = new Map(items.map((i) => [i.slug, i]));
  const path = learningPath(items, attempts, stages);
  const finished = new Set(path.filter((p) => p.level === "Basic" && p.cleared).map((p) => p.topic));
  const weakTags = {};
  for (const a of latest) if (!isClean(a)) for (const t of a.tags ?? []) weakTags[t] = (weakTags[t] ?? 0) + 1;
  const score = (i) => (i.popularity ?? 0) + (i.tags ?? []).reduce((n, t) => n + 10 * Math.min(3, weakTags[t] ?? 0), 0);

  /** The untried questions of a part, best first. Basics go step by step. */
  const candidates = (part) => {
    const open = part.items.filter((i) => !tried.has(i.slug));
    if (part.level === "Basic") {
      const extra = part.extras.filter((i) => !tried.has(i.slug));
      const last = latest.filter((a) => a.topic === part.topic).slice(-2);
      // Two in a row that weren't clean: an easy extra before the next step.
      const stuck = last.length === 2 && !last.some(isClean);
      return stuck ? [...extra.slice(0, 1), ...open, ...extra.slice(1)] : [...open, ...extra];
    }
    // Each clean solve moves you from the easiest third of the level to the next one.
    const size = Math.ceil(part.items.length / NEEDED);
    const step = Math.min(part.clean, NEEDED - 1);
    const third = new Set(part.items.slice(step * size, (step + 1) * size));
    return [...open.filter((i) => third.has(i)).sort((a, b) => score(b) - score(a) || byOrder(a, b)), ...open.filter((i) => !third.has(i))];
  };

  const picks = [];
  for (const part of path) {
    if (picks.length >= count) break;
    if (part.cleared) continue;
    // Mostly where you are now, then a look at what follows.
    const take = picks.length ? 1 : Math.max(1, count - 2);
    for (const item of candidates(part).slice(0, take)) picks.push({ item, why: part.seen ? "focus" : "new", reason: partReason(part, item) });
  }

  const retries = latest
    .filter((a) => !isClean(a) && now - a.at >= RETRY_AFTER && bySlug.has(a.slug) && !finished.has(a.topic))
    .map((a) => ({ item: bySlug.get(a.slug), why: "retry", reason: retryReason(a) }));
  if (retries.length) {
    // One retry at a time, and not two in a row, so old mistakes don't take over.
    const times = attempts.filter((a) => a.slug === latest.at(-1).slug).length;
    picks.splice(times > 1 && picks.length ? 1 : 0, 0, retries[0]);
  }
  return picks.slice(0, count);
}

function retryReason(a) {
  if (!a.solved) return "You didn't finish this one last time.";
  if (a.coach) return "You solved this with the coach. Try it alone.";
  if (a.tries > MAX_TRIES) return `This took ${a.tries + 1} submits last time.`;
  return "This took longer than it should last time.";
}

function partReason(part, item) {
  if (item.extra) return `Extra practice in ${part.topic}.`;
  if (part.level === "Basic") {
    const n = part.items.indexOf(item) + 1;
    const checkpoint = n > part.items.length - CHECKPOINT ? " (checkpoint)" : "";
    return `${part.topic}, step ${n} of ${part.items.length}${checkpoint}.`;
  }
  if (part.level === "Hard") return `A stretch in ${part.topic}.`;
  if (!part.seen) return `First ${part.level} question in ${part.topic}.`;
  const left = NEEDED - part.clean;
  return `${left} more clean ${left === 1 ? "solve" : "solves"} to clear ${part.level} ${part.topic}.`;
}
