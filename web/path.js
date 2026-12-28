// The path on Home: every stage, its units, and the steps in each unit. No page code, so it can be tested alone.
import { CHECKPOINT, isClean, latestAttempts, learningPath, NEEDED, WINDOW } from "./skills.js";

export const markOf = (a) => (!a ? "" : isClean(a) ? "clean" : a.solved ? "helped" : "missed");

/** The steps of a basics unit, with its last few as the checkpoint. */
function basicSteps(part, latest) {
  const gate = part.items.length - CHECKPOINT;
  return part.items.map((item, i) => ({ item, mark: markOf(latest.get(item.slug)), checkpoint: i >= gate }));
}

/** What you've solved cleanly at this level, then a question from each harder third that is left. */
function levelSteps(part, latest) {
  const solved = [...latest.values()]
    .filter((a) => a.topic === part.topic && a.difficulty === part.level)
    .slice(-WINDOW).filter(isClean).slice(-NEEDED);
  const steps = solved.map((a) => ({ item: part.items.find((i) => i.slug === a.slug) ?? a, mark: "clean" }));
  if (part.cleared) return steps;
  const size = Math.ceil(part.items.length / NEEDED);
  const used = new Set();
  for (let third = steps.length; third < NEEDED; third++) {
    const open = (i) => !latest.has(i.slug) && !used.has(i.slug);
    const item = part.items.slice(third * size).find(open) ?? part.items.find(open);
    if (!item) break;
    used.add(item.slug);
    steps.push({ item, mark: "" });
  }
  return steps;
}

/**
 * [{ name, units, done }], one per stage and a last one for the Hard questions.
 * A unit is { topic, level, steps, clean, total, done, current }, and a step { item, mark, checkpoint, start }.
 * `first` is the recommended pick. Its step gets `start`, in the one unit that is `current`.
 */
export function buildPath(items, attempts, stages, first) {
  const latest = new Map(latestAttempts(attempts).map((a) => [a.slug, a]));
  const parts = learningPath(items, attempts, stages).filter((p) => p.items.length);
  const has = (part) => [...part.items, ...(part.extras ?? [])].some((i) => i.slug === first.item.slug);
  const open = parts.filter((p) => !p.cleared);
  const current = first && (open.find(has) ?? open[0]);

  const unit = (part) => {
    const basic = part.level === "Basic";
    const steps = basic ? basicSteps(part, latest) : levelSteps(part, latest);
    if (part === current) {
      const at = steps.findIndex((s) => s.item.slug === first.item.slug);
      const next = steps.findIndex((s) => !s.mark);
      if (at >= 0) steps[at].start = true;
      // A retry, extra practice or a better pick than the one shown: it goes where you are now.
      else steps.splice(next < 0 ? steps.length : next, !basic && next >= 0 ? 1 : 0, { item: first.item, mark: markOf(latest.get(first.item.slug)), start: true });
    }
    return {
      topic: part.topic, level: part.level, steps, done: part.cleared, current: part === current,
      clean: Math.min(part.clean, basic ? part.items.length : NEEDED), total: basic ? part.items.length : NEEDED,
    };
  };
  const group = (name, mine) => {
    const units = parts.filter(mine).map(unit);
    return { name, units, done: units.length > 0 && units.every((u) => u.done) };
  };
  return [
    ...stages.map((s) => group(s.name, (p) => p.level !== "Hard" && s.topics.includes(p.topic))),
    group("Hard questions", (p) => p.level === "Hard"),
  ].filter((s) => s.units.length);
}
